from datetime import datetime, timedelta
from typing import List, Optional


def get_period_range(start_period: str, end_period: Optional[str] = None) -> List[str]:
    """Retorna lista de períodos entre start e end"""
    periods = []

    start_date = datetime.strptime(start_period, "%Y-%m")

    if end_period:
        end_date = datetime.strptime(end_period, "%Y-%m")
    else:
        end_date = start_date

    current = start_date
    while current <= end_date:
        periods.append(current.strftime("%Y-%m"))
        # Adiciona um mês
        if current.month == 12:
            current = current.replace(year=current.year + 1, month=1)
        else:
            current = current.replace(month=current.month + 1)

    return periods


def get_current_period() -> str:
    """Retorna período atual"""
    return datetime.now().strftime("%Y-%m")


def get_previous_period(period: str, months_back: int = 1) -> str:
    """Retorna período anterior"""
    date = datetime.strptime(period, "%Y-%m")

    # Subtrai meses
    for _ in range(months_back):
        if date.month == 1:
            date = date.replace(year=date.year - 1, month=12)
        else:
            date = date.replace(month=date.month - 1)

    return date.strftime("%Y-%m")


def validate_period_sequence(periods: List[str]) -> bool:
    """Valida se períodos estão em sequência cronológica"""
    sorted_periods = sorted(periods)
    return periods == sorted_periods