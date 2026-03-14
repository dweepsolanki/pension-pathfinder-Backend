from dataclasses import dataclass
from typing import List, Optional
import random


@dataclass
class CareerMode:
    salary_growth: float
    contribution_ratio: float
    inflation: float
    return_rate: float
    volatility: float


# ✅ FINAL career modes (frontend aligned)
CAREER_MODES = {
    "conservative": CareerMode(
        salary_growth=0.04,
        contribution_ratio=0.12,
        inflation=0.06,
        return_rate=0.07,
        volatility=0.05,
    ),
    "balanced": CareerMode(
        salary_growth=0.06,
        contribution_ratio=0.15,
        inflation=0.06,
        return_rate=0.09,
        volatility=0.10,
    ),
    "aggressive": CareerMode(
        salary_growth=0.08,
        contribution_ratio=0.18,
        inflation=0.06,
        return_rate=0.11,
        volatility=0.18,
    ),
}


def simulate_retirement(
    age: int,
    retirement_age: int,
    current_salary: float,
    monthly_contribution: float,
    career_mode: str = "balanced",
    custom_timeline: Optional[List[dict]] = None
):

    years = retirement_age - age

    if career_mode not in CAREER_MODES:
        raise ValueError(
            f"Invalid career_mode '{career_mode}'. "
            f"Valid options are: {list(CAREER_MODES.keys())}"
        )

    mode = CAREER_MODES[career_mode]

    corpus = 0
    salary = current_salary
    contribution = monthly_contribution

    for year in range(years):

        if custom_timeline:
            for point in custom_timeline:
                if point["age"] == age + year:
                    salary = point["salary"]
                    contribution = salary * mode.contribution_ratio / 12

        shock = random.uniform(-mode.volatility, mode.volatility)

        annual_investment = contribution * 12
        corpus = (corpus + annual_investment) * (1 + mode.return_rate + shock)

        salary *= (1 + mode.salary_growth)
        contribution = salary * mode.contribution_ratio / 12

    real_corpus = corpus / ((1 + mode.inflation) ** years)
    projected_corpus = round(real_corpus, 2)

    return projected_corpus


def confidence_score(
    corpus: float,
    monthly_contribution: float,
    current_salary: float,
    age: int,
    retirement_age: int,
    career_mode: str
):
    years_left = retirement_age - age

    # Saving behaviour score
    contribution_ratio = monthly_contribution / (current_salary / 12)

    if contribution_ratio < 0.05:
        behaviour_score = 20
    elif contribution_ratio < 0.10:
        behaviour_score = 40
    elif contribution_ratio < 0.20:
        behaviour_score = 65
    else:
        behaviour_score = 85

    # Time advantage
    if years_left > 35:
        time_score = 90
    elif years_left > 25:
        time_score = 70
    elif years_left > 15:
        time_score = 50
    else:
        time_score = 30

    # Career growth bonus (aligned with modes)
    career_bonus_map = {
        "conservative": 0,
        "balanced": 5,
        "aggressive": 10,
    }
    career_score = career_bonus_map.get(career_mode, 0)

    # Corpus sustainability
    if corpus < 3000000:
        corpus_score = 20
    elif corpus < 8000000:
        corpus_score = 40
    elif corpus < 15000000:
        corpus_score = 65
    elif corpus < 30000000:
        corpus_score = 80
    else:
        corpus_score = 95

    final_score = (
        behaviour_score * 0.35 +
        time_score * 0.25 +
        corpus_score * 0.30 +
        career_score * 0.10
    )

    return int(min(95, max(15, final_score)))


def future_life_category(corpus: float, retirement_age: int = 60):
    annual_income = corpus * 0.04
    monthly_income = annual_income / 12

    if monthly_income < 20000:
        return "struggle"
    elif monthly_income < 40000:
        return "basic"
    elif monthly_income < 80000:
        return "comfortable"
    else:
        return "luxury"