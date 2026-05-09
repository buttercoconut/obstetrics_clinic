# Core logic for pregnancy week calculation and risk factor assessment
from datetime import date
from typing import List

# Sample risk factors
RISK_FACTORS = {
    'age': {
        'high': lambda age: age >= 35,
        'low': lambda age: age < 35,
    },
    'previous_pregnancy': {
        'high': lambda prev: prev >= 3,
        'low': lambda prev: prev < 3,
    },
    'medical_conditions': {
        'high': lambda conds: 'diabetes' in conds or 'hypertension' in conds,
        'low': lambda conds: True,
    },
}


def calculate_pregnancy_week(last_menstrual_date: date) -> int:
    """Return the current pregnancy week based on last menstrual period."""
    today = date.today()
    delta = today - last_menstrual_date
    return delta.days // 7


def assess_risk_factors(age: int, previous_pregnancy: int, medical_conditions: List[str]) -> str:
    """Return a risk level string based on simple heuristics."""
    risk = 0
    if RISK_FACTORS['age']['high'](age):
        risk += 1
    if RISK_FACTORS['previous_pregnancy']['high'](previous_pregnancy):
        risk += 1
    if RISK_FACTORS['medical_conditions']['high'](medical_conditions):
        risk += 1
    if risk == 0:
        return 'low'
    elif risk == 1:
        return 'moderate'
    else:
        return 'high'
