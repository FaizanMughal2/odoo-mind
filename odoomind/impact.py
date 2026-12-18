"""Time-and-money-saved calculator shown in the Impact tab and used in the PRD."""

from __future__ import annotations

from dataclasses import dataclass

WEEKS_PER_MONTH = 52 / 12  # 4.33


@dataclass
class ImpactResult:
    questions_per_month: float
    hours_saved_per_month: float
    money_saved_per_month: float
    money_saved_per_year: float


def calculate(employees: int, questions_per_week: float, minutes_saved_per_question: float,
              hourly_cost: float) -> ImpactResult:
    """
    questions/month = employees x questions per employee per week x 52/12
    hours saved/month = questions/month x minutes saved per question / 60
    money saved/month = hours saved/month x hourly cost
    """
    if min(employees, questions_per_week, minutes_saved_per_question, hourly_cost) < 0:
        raise ValueError("Inputs must not be negative")
    questions = employees * questions_per_week * WEEKS_PER_MONTH
    hours = questions * minutes_saved_per_question / 60
    money = hours * hourly_cost
    return ImpactResult(questions, hours, money, money * 12)


@dataclass
class CombinedImpact:
    leaders: ImpactResult   # live-data questions instead of opening reports
    staff: ImpactResult     # how-to questions instead of asking colleagues
    hours_per_month: float
    money_per_month: float
    money_per_year: float


def combined(leaders: tuple[int, float, float, float], staff: tuple[int, float, float, float]) -> CombinedImpact:
    """Each tuple is (people, questions per person per week, minutes saved per question, hourly cost)."""
    lead, st = calculate(*leaders), calculate(*staff)
    money = lead.money_saved_per_month + st.money_saved_per_month
    return CombinedImpact(lead, st, lead.hours_saved_per_month + st.hours_saved_per_month, money, money * 12)


def monthly_series_groups(groups: dict[str, float], adoption_months: int = 6, months: int = 12) -> list[dict]:
    """Cumulative savings per group (full monthly saving given per group), with a linear adoption ramp."""
    rows, totals = [], {g: 0.0 for g in groups}
    for m in range(1, months + 1):
        adoption = min(1.0, m / adoption_months) if adoption_months else 1.0
        row = {"month": m}
        for g, monthly in groups.items():
            totals[g] += monthly * adoption
            row[g] = totals[g]
        rows.append(row)
    return rows


def monthly_series(employees: int, questions_per_week: float, minutes_saved_per_question: float,
                   hourly_cost: float, adoption_months: int = 6, months: int = 12) -> list[dict]:
    """Cumulative savings over a year, with usage ramping up linearly over the adoption period."""
    full = calculate(employees, questions_per_week, minutes_saved_per_question, hourly_cost)
    rows, total = [], 0.0
    for m in range(1, months + 1):
        adoption = min(1.0, m / adoption_months) if adoption_months else 1.0
        saved = full.money_saved_per_month * adoption
        total += saved
        rows.append({"month": m, "adoption": adoption, "saved_this_month": saved, "cumulative": total})
    return rows
