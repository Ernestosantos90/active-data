from typing import Dict, Any, List
from .hash_utils import generate_transaction_hash


def compare_transactions(existing: Dict[str, Any], new: Dict[str, Any]) -> str:
    """
    Compara duas transações e retorna o tipo de conflito

    Returns:
        'none' - sem conflito
        'duplicate' - transação duplicada
        'inconsistent' - dados diferentes
    """
    existing_hash = generate_transaction_hash(existing)
    new_hash = generate_transaction_hash(new)

    if existing_hash == new_hash:
        return "duplicate"
    else:
        return "inconsistent"


def find_duplicates(
    transactions: List[Dict[str, Any]],
) -> List[Dict[str, Any]]:
    """Encontra transações duplicadas na lista"""
    seen_hashes = set()
    duplicates = []

    for transaction in transactions:
        hash_value = generate_transaction_hash(transaction)
        if hash_value in seen_hashes:
            duplicates.append(transaction)
        else:
            seen_hashes.add(hash_value)

    return duplicates


def merge_transaction_data(
    existing: Dict[str, Any], new: Dict[str, Any]
) -> Dict[str, Any]:
    """Mescla dados de transações (estratégia básica)"""
    # Por enquanto, mantém os dados existentes
    # Pode ser expandido com lógica de mesclagem específica
    return existing
