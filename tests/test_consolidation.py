import pytest
from unittest.mock import Mock

from app.services.consolidation_service import ConsolidationService
from app.repositories.excel_repository import ExcelRepository
from app.repositories.batch_repository import BatchRepository
from app.repositories.audit_repository import AuditRepository


class TestConsolidationService:
    """Testes para ConsolidationService"""

    @pytest.fixture
    def consolidation_service(self):
        """Fixture para ConsolidationService"""
        return ConsolidationService()

    @pytest.fixture
    def mock_excel_repo(self):
        """Mock para ExcelRepository"""
        return Mock(spec=ExcelRepository)

    @pytest.fixture
    def mock_batch_repo(self):
        """Mock para BatchRepository"""
        return Mock(spec=BatchRepository)

    def test_consolidate_batch_success(self, consolidation_service, mock_excel_repo, mock_batch_repo):
        """Testa consolidação de lote com sucesso"""
        # Arrange
        consolidation_service.excel_repo = mock_excel_repo
        consolidation_service.batch_repo = mock_batch_repo
        consolidation_service.audit_repo = Mock()

        batch_id = "test-batch-123"
        new_transactions = [
            {'id': 1, 'period': '2024-01', 'hash': 'hash1'},
            {'id': 2, 'period': '2024-01', 'hash': 'hash2'}
        ]

        mock_batch_repo.get_batch.return_value = {
            'batch_id': batch_id,
            'transactions': new_transactions
        }
        mock_excel_repo.load_main_data.return_value.empty = True  # DataFrame vazio

        # Act
        result = consolidation_service.consolidate_batch(batch_id)

        # Assert
        assert result['batch_id'] == batch_id
        assert result['status'] == 'completed'
        assert result['consolidated_records'] == 2
        mock_excel_repo.save_main_data.assert_called_once()

    def test_consolidate_batch_not_found(self, consolidation_service, mock_batch_repo):
        """Testa consolidação de lote inexistente"""
        # Arrange
        consolidation_service.batch_repo = mock_batch_repo
        mock_batch_repo.get_batch.return_value = None

        # Act & Assert
        with pytest.raises(ValueError, match="Lote não encontrado"):
            consolidation_service.consolidate_batch("nonexistent-batch")

    def test_apply_consolidation_rules(self, consolidation_service):
        """Testa aplicação de regras de consolidação"""
        # Arrange
        existing = [
            {'id': 1, 'period': '2024-01', 'hash': 'hash1'},
        ]
        new = [
            {'id': 2, 'period': '2024-01', 'hash': 'hash2'},  # Novo
            {'id': 3, 'period': '2024-01', 'hash': 'hash1'},  # Duplicata
        ]

        # Act
        consolidated, conflicts = consolidation_service._apply_consolidation_rules(existing, new)

        # Assert
        assert len(consolidated) == 2  # 1 existente + 1 novo
        assert len(conflicts) == 1  # 1 duplicata
        assert conflicts[0]['type'] == 'duplicate'