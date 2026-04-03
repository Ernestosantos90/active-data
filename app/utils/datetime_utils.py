from datetime import datetime, date
from typing import Optional


def parse_date(date_str: str) -> Optional[datetime]:
    """Converte string para datetime"""
    formats = [
        "%Y-%m-%d",
        "%d/%m/%Y",
        "%m/%d/%Y",
        "%Y/%m/%d %H:%M:%S",
        "%d/%m/%Y %H:%M:%S"
    ]

    for fmt in formats:
        try:
            return datetime.strptime(date_str, fmt)
        except ValueError:
            continue
    return None


def format_date(dt: datetime) -> str:
    """Formata datetime para string"""
    return dt.strftime("%Y-%m-%d")


def get_period_from_date(dt: datetime) -> str:
    """Extrai período YYYY-MM da data"""
    return dt.strftime("%Y-%m")


def get_period_from_string(date_str: str) -> Optional[str]:
    """Extrai período de string de data"""
    dt = parse_date(date_str)
    return get_period_from_date(dt) if dt else None


def is_valid_period(period: str) -> bool:
    """Valida formato de período YYYY-MM"""
    try:
        datetime.strptime(period, "%Y-%m")
        return True
    except ValueError:
        return False