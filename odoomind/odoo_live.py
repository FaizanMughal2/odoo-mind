"""Read-only access to a live Odoo database for the "Live Odoo (demo)" tab.

Safety design:
- Only read methods can be called (READ_ONLY_METHODS). There is no code path to create, write or delete.
- The AI agent (odoo_agent.py) writes its own query plan, but every plan is validated here and in
  odoo_agent.py before it runs: allow-listed models only, real fields only (checked against
  fields_get), no sensitive fields, read-only methods only, bounded row counts.

Protocols (checked against the Odoo 20.0 developer docs):
- "json2": the External JSON-2 API (/json/2/<model>/<method>, bearer API key), Odoo 19+.
- "xmlrpc": the older XML-RPC API (/xmlrpc/2), deprecated since Odoo 19, still available in 20.
- "auto" (default): JSON-2 for Odoo 19+, XML-RPC for older servers.
"""

from __future__ import annotations

import json
import urllib.error
import urllib.request
import xmlrpc.client
from dataclasses import dataclass

from .secret_store import get_secret

READ_ONLY_METHODS = frozenset({"search_read", "search_count", "fields_get"})
MAX_ROWS = 50  # rows shown and passed to the LLM
TIMEOUT = 20


class OdooError(Exception):
    """Connection or query failure. `user_message` is safe to show in the UI."""

    def __init__(self, message: str, user_message: str | None = None):
        super().__init__(message)
        self.user_message = user_message or "Could not read data from Odoo right now. Please try again."


# --- Settings ---------------------------------------------------------------

@dataclass
class OdooSettings:
    url: str
    db: str
    user: str
    api_key: str
    protocol: str = "auto"


def load_settings() -> OdooSettings | None:
    """None when the tab should be hidden (feature flag: credentials not configured)."""
    url, db, key = get_secret("ODOO_URL"), get_secret("ODOO_DB"), get_secret("ODOO_API_KEY")
    if not (url and db and key):
        return None
    return OdooSettings(url.rstrip("/"), db, get_secret("ODOO_USER", "") or "", key,
                        (get_secret("ODOO_PROTOCOL", "auto") or "auto").lower())


# --- Client -----------------------------------------------------------------

class OdooClient:
    def __init__(self, settings: OdooSettings):
        self.s = settings
        self._fields: dict[str, dict[str, dict]] = {}
        self._uid: int | None = None
        self.version = self._server_version()
        major = self.version[0] if self.version and isinstance(self.version[0], int) else 0
        self.protocol = settings.protocol if settings.protocol != "auto" else ("json2" if major >= 19 else "xmlrpc")
        if self.protocol == "xmlrpc":
            self._login()

    # -- transport --
    def _server_version(self) -> list:
        try:
            info = xmlrpc.client.ServerProxy(f"{self.s.url}/xmlrpc/2/common", allow_none=True).version()
            return list(info.get("server_version_info", []))
        except Exception:
            # Odoo versions that dropped XML-RPC can still be reached through JSON-2.
            return [99]

    def _login(self) -> None:
        if not self.s.user:
            raise OdooError("ODOO_USER is required for XML-RPC", "Odoo login is not configured (ODOO_USER missing).")
        try:
            common = xmlrpc.client.ServerProxy(f"{self.s.url}/xmlrpc/2/common", allow_none=True)
            self._uid = common.authenticate(self.s.db, self.s.user, self.s.api_key, {})
        except Exception as exc:
            raise OdooError(str(exc), "Could not connect to the Odoo server.") from exc
        if not self._uid:
            raise OdooError("authentication failed", "Odoo rejected the login. Check the user and API key.")

    def call(self, model: str, method: str, **kwargs):
        if method not in READ_ONLY_METHODS:
            raise OdooError(f"method {method} is not allowed", "Only read-only operations are allowed.")
        if self.protocol == "json2":
            return self._call_json2(model, method, kwargs)
        return self._call_xmlrpc(model, method, kwargs)

    def _call_json2(self, model: str, method: str, params: dict):
        req = urllib.request.Request(
            f"{self.s.url}/json/2/{model}/{method}",
            data=json.dumps(params).encode("utf-8"),
            headers={
                "Authorization": f"bearer {self.s.api_key}",
                "X-Odoo-Database": self.s.db,
                "Content-Type": "application/json; charset=utf-8",
                "User-Agent": "OdooMind/1.0",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            try:
                detail = json.loads(exc.read().decode("utf-8")).get("message", "")
            except Exception:
                detail = ""
            if exc.code == 401:
                raise OdooError(f"401 {detail}", "Odoo rejected the API key.") from exc
            if exc.code == 403:
                raise OdooError(f"403 {detail}", "This Odoo user is not allowed to read that data.") from exc
            raise OdooError(f"HTTP {exc.code} {detail}") from exc
        except (urllib.error.URLError, TimeoutError) as exc:
            raise OdooError(str(exc), "Could not reach the Odoo server.") from exc

    def _call_xmlrpc(self, model: str, method: str, params: dict):
        args = [params.pop("domain")] if "domain" in params else []
        try:
            obj = xmlrpc.client.ServerProxy(f"{self.s.url}/xmlrpc/2/object", allow_none=True)
            return obj.execute_kw(self.s.db, self._uid, self.s.api_key, model, method, args, params)
        except xmlrpc.client.Fault as exc:
            if "AccessError" in exc.faultString:
                raise OdooError(exc.faultString[:300], "This Odoo user is not allowed to read that data.") from exc
            raise OdooError(exc.faultString[:300]) from exc
        except Exception as exc:
            raise OdooError(str(exc), "Could not reach the Odoo server.") from exc

    # -- helpers --
    def fields_info(self, model: str) -> dict[str, dict]:
        """Field metadata from the live database (cached): type, label, relation, selection, store."""
        if model not in self._fields:
            self._fields[model] = self.call(
                model, "fields_get", attributes=["string", "type", "relation", "selection", "store"])
        return self._fields[model]

    def search_read(self, model: str, domain: list, fields: list[str], limit: int, order: str | None):
        params = {"domain": domain, "fields": fields, "limit": limit}
        if order:
            params["order"] = order
        return self.call(model, "search_read", **params)

    def count(self, model: str, domain: list) -> int:
        return self.call(model, "search_count", domain=domain)
