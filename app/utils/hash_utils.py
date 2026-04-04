import hashlib
from typing import Dict, Any


def generate_hash(data: Dict[str, Any]) -> str:
    """Gera hash SHA256 dos dados"""
    # Ordena as chaves para consistência
    sorted_data = {k: data[k] for k in sorted(data.keys())}

    # Converte para string JSON
    data_str = str(sorted_data)

    # Gera hash
    return hashlib.sha256(data_str.encode()).hexdigest()


def generate_transaction_hash(transaction: Dict[str, Any]) -> str:
    """Gera hash específico para transação (excluindo campos de auditoria)"""
    # Campos a excluir do hash
    exclude_fields = [
        "import_date",
        "batch_id",
        "version",
        "hash",
        "is_active",
    ]

    # Filtra dados relevantes
    hash_data = {
        k: v for k, v in transaction.items() if k not in exclude_fields
    }

    return generate_hash(hash_data)
