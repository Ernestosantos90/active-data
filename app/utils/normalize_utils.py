import re
from typing import Dict, Any


def normalize_currency(value: str) -> float:
    """Normaliza valor monetário para float"""
    if isinstance(value, (int, float)):
        return float(value)

    # Remove símbolos de moeda e espaços
    cleaned = re.sub(r"[R$\s€£¥,]", "", str(value))

    # Trata separadores decimais
    if "." in cleaned and "," in cleaned:
        # Formato brasileiro: 1.234,56
        cleaned = cleaned.replace(".", "").replace(",", ".")
    elif "," in cleaned:
        # Formato americano: 1,234.56
        cleaned = cleaned.replace(",", "")

    try:
        return float(cleaned)
    except ValueError:
        return 0.0


def normalize_company_name(name: str) -> str:
    """Normaliza nome da empresa"""
    if not name:
        return ""

    # Remove espaços extras e capitaliza
    normalized = " ".join(name.split()).title()
    return normalized


def normalize_country_code(country: str) -> str:
    """Normaliza código de país"""
    country_map = {
        "BR": "BRA",
        "BRA": "BRA",
        "BRASIL": "BRA",
        "US": "USA",
        "USA": "USA",
        "UNITED STATES": "USA",
        "PT": "PRT",
        "PRT": "PRT",
        "PORTUGAL": "PRT",
        # Adicionar mais mapeamentos conforme necessário
    }

    return country_map.get(country.upper(), country.upper())


def normalize_category(category: str) -> str:
    """Normaliza categoria"""
    category_map = {
        "AP": "accounts_payable",
        "AR": "accounts_receivable",
        "BANK": "bank_statements",
        "MARKETING": "marketing_expenses",
        "CONTAS A PAGAR": "accounts_payable",
        "CONTAS A RECEBER": "accounts_receivable",
        "BANCO": "bank_statements",
        "MARKETING": "marketing_expenses",
    }

    return category_map.get(category.upper(), category.lower())


def calculate_profit(revenue: float, fees: float) -> float:
    """Calcula lucro"""
    return revenue - fees


def normalize_transaction_data(data: Dict[str, Any]) -> Dict[str, Any]:
    """Normaliza dados completos da transação"""
    normalized = data.copy()

    # Normaliza valores monetários
    if "revenue" in normalized:
        normalized["revenue"] = normalize_currency(normalized["revenue"])
    if "fees" in normalized:
        normalized["fees"] = normalize_currency(normalized["fees"])

    # Calcula profit se não fornecido
    if "profit" not in normalized or normalized["profit"] == 0:
        revenue = normalized.get("revenue", 0)
        fees = normalized.get("fees", 0)
        normalized["profit"] = calculate_profit(revenue, fees)

    # Normaliza textos
    if "company" in normalized:
        normalized["company"] = normalize_company_name(normalized["company"])
    if "country" in normalized:
        normalized["country"] = normalize_country_code(normalized["country"])
    if "category" in normalized:
        normalized["category"] = normalize_category(normalized["category"])

    return normalized
