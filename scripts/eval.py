"""Run the evaluation questions and print a report.

Usage:
  python scripts/eval.py                   # full RAG (embeds + 1 LLM call per question that passes the gate)
  python scripts/eval.py --retrieval-only  # embeddings only: retrieval hit rate + score table to tune MIN_SIMILARITY
  python scripts/eval.py --sleep 4         # pause between questions to stay under free-tier rate limits
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from odoomind import config, llm, rag  # noqa: E402
from odoomind.retriever import Retriever  # noqa: E402

QUESTIONS_FILE = config.ROOT / "data" / "eval_questions.json"


def source_matches(source: str, expected: list[str]) -> bool:
    return any(e in source for e in expected)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--retrieval-only", action="store_true")
    parser.add_argument("--sleep", type=float, default=2.0, help="seconds between questions")
    args = parser.parse_args()

    questions = json.loads(QUESTIONS_FILE.read_text(encoding="utf-8"))["questions"]
    retriever = Retriever()
    rows = []

    for q in questions:
        row = {"id": q["id"], "type": q["type"], "question": q["question"]}
        try:
            if args.retrieval_only:
                hits = retriever.search(q["question"])
                row["top_score"] = hits[0].score if hits else 0.0
                row["top_sources"] = [h.chunk["source"] for h in hits]
                if q["type"] == "in_scope":
                    row["retrieval_hit"] = any(source_matches(s, q["expected_sources"]) for s in row["top_sources"])
            else:
                ans = rag.answer(q["question"], retriever)
                row.update(top_score=ans.top_score, refused=ans.refused, reason=ans.reason,
                           answer=ans.text, sources=[s.source for s in ans.sources])
                if q["type"] == "in_scope":
                    cited_ok = any(source_matches(s, q["expected_sources"]) for s in row["sources"])
                    kw_ok = any(k.lower() in ans.text.lower() for k in q["keywords"])
                    row["correct"] = (not ans.refused) and cited_ok and kw_ok
                    row["checks"] = {"answered": not ans.refused, "expected_source_cited": cited_ok, "keyword": kw_ok}
                else:
                    row["correct"] = ans.refused
        except llm.LLMError as exc:
            row["error"] = f"{type(exc).__name__}: {exc}"
            row["correct"] = False
        rows.append(row)
        status = "OK " if row.get("correct", row.get("retrieval_hit", True)) else "XX "
        print(f"{status} #{q['id']:2d} [{q['type']:12s}] score={row.get('top_score', 0):.3f}  {q['question']}")
        if "error" in row:
            print(f"      ERROR {row['error'][:200]}")
        elif not args.retrieval_only and not row["correct"]:
            print(f"      checks={row.get('checks')} reason={row.get('reason')}\n      answer: {row['answer'][:300]!r}")
        time.sleep(args.sleep)

    print("\n" + "=" * 70)
    ins = [r for r in rows if r["type"] == "in_scope"]
    outs = [r for r in rows if r["type"] == "out_of_scope"]
    if args.retrieval_only:
        hit = sum(r.get("retrieval_hit", False) for r in ins)
        print(f"Retrieval: expected source in top-{config.TOP_K} for {hit}/{len(ins)} in-scope questions")
        in_scores = sorted(r["top_score"] for r in ins if "top_score" in r)
        out_scores = sorted(r["top_score"] for r in outs if "top_score" in r)
        print(f"In-scope top scores:     min={in_scores[0]:.3f}  all={[round(s, 3) for s in in_scores]}")
        print(f"Out-of-scope top scores: max={out_scores[-1]:.3f}  all={[round(s, 3) for s in out_scores]}")
        print(f"Current MIN_SIMILARITY = {config.MIN_SIMILARITY}. A good threshold sits between the "
              f"highest out-of-scope score and the lowest in-scope score (if they separate).")
    else:
        styles = {q["id"]: q.get("style", "formal") for q in questions}
        for style in ("formal", "casual"):
            group = [r for r in ins if styles[r["id"]] == style]
            if group:
                print(f"In-scope ({style}) correct with sources: {sum(r['correct'] for r in group)}/{len(group)}")
        print(f"In-scope total correct with sources:      {sum(r['correct'] for r in ins)}/{len(ins)} (target >= 80%)")
        print(f"Out-of-scope correctly refused:           {sum(r['correct'] for r in outs)}/{len(outs)}")
        gated = sum(1 for r in rows if r.get("reason") == "low_similarity")
        print(f"Refused by similarity gate (no LLM call): {gated}")
    report = config.ROOT / ("eval_report_retrieval.json" if args.retrieval_only else "eval_report.json")
    report.write_text(json.dumps(rows, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"Details: {report.name}")


if __name__ == "__main__":
    main()
