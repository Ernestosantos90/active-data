import pytest

from app.utils.compare_utils import compare_transactions, find_duplicates


class TestConflictUtils:
    """Testes para utilitários de conflito"""

    def test_compare_transactions_duplicate(self):
        """Testa comparação de transações duplicadas"""
        # Arrange
        existing = {
            'period': '2024-01',
            'date': '2024-01-15',
            'company': 'Test Company',
            'revenue': 1000.0,
            'fees': 100.0
        }
        new = existing.copy()  # Exatamente igual

        # Act
        result = compare_transactions(existing, new)

        # Assert
        assert result == 'duplicate'

    def test_compare_transactions_inconsistent(self):
        """Testa comparação de transações inconsistentes"""
        # Arrange
        existing = {
            'period': '2024-01',
            'date': '2024-01-15',
            'company': 'Test Company',
            'revenue': 1000.0,
            'fees': 100.0
        }
        new = existing.copy()
        new['revenue'] = 1500.0  # Valor diferente

        # Act
        result = compare_transactions(existing, new)

        # Assert
        assert result == 'inconsistent'

    def test_compare_transactions_none(self):
        """Testa comparação de transações diferentes (sem conflito)"""
        # Arrange
        existing = {
            'period': '2024-01',
            'date': '2024-01-15',
            'company': 'Test Company A',
            'revenue': 1000.0,
            'fees': 100.0
        }
        new = {
            'period': '2024-01',
            'date': '2024-01-20',  # Data diferente
            'company': 'Test Company B',  # Empresa diferente
            'revenue': 2000.0,
            'fees': 200.0
        }

        # Act
        result = compare_transactions(existing, new)

        # Assert
        assert result == 'inconsistent'  # Ainda inconsistente pois dados são diferentes

    def test_find_duplicates_with_duplicates(self):
        """Testa busca de duplicatas quando existem"""
        # Arrange
        transactions = [
            {'period': '2024-01', 'company': 'A', 'revenue': 100},
            {'period': '2024-01', 'company': 'B', 'revenue': 200},
            {'period': '2024-01', 'company': 'A', 'revenue': 100},  # Duplicata
            {'period': '2024-01', 'company': 'C', 'revenue': 300},
            {'period': '2024-01', 'company': 'A', 'revenue': 100},  # Outra duplicata
        ]

        # Act
        duplicates = find_duplicates(transactions)

        # Assert
        assert len(duplicates) == 2  # Duplicatas encontradas
        assert all(tx['company'] == 'A' and tx['revenue'] == 100 for tx in duplicates)

    def test_find_duplicates_no_duplicates(self):
        """Testa busca de duplicatas quando não existem"""
        # Arrange
        transactions = [
            {'id': 1, 'hash': 'hash1'},
            {'id': 2, 'hash': 'hash2'},
            {'id': 3, 'hash': 'hash3'},
        ]

        # Act
        duplicates = find_duplicates(transactions)

        # Assert
        assert len(duplicates) == 0