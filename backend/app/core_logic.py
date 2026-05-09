# core_logic.py
from datetime import date

def calculate_gestational_age(birth_date: date, current_date: date) -> int:
    """임신 주수 계산: 출산 예정일이 아닌 현재 날짜 기준."""
    delta = current_date - birth_date
    return delta.days // 7

def risk_factor_evaluation(patient_info: dict) -> list:
    """간단 위험 요인 판단: 고혈압, 당뇨병 여부."""
    risks = []
    if patient_info.get('hypertension'):
        risks.append('Hypertension')
    if patient_info.get('diabetes'):
        risks.append('Diabetes')
    return risks
