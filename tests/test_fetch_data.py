import pytest
from unittest.mock import Mock, patch
from datetime import datetime

from app.services.fetch_service import FetchService
from app.repositories.batch_repository import BatchRepository
from app.repositories.audit_repository import AuditRepository


class TestFetchService:
    """Testes para FetchService"""

    @pytest.fixture
    def fetch_service(self):
        """Fixture para FetchService"""
        return FetchService()

    @pytest.fixture
    def mock_batch_repo(self):
        """Mock para BatchRepository"""
        return Mock(spec=BatchRepository)

    @pytest.fixture
    def mock_audit_repo(self):
        """Mock para AuditRepository"""
        return Mock(spec=AuditRepository)

    def test_fetch_data_success(self, fetch_service, mock_batch_repo, mock_audit_repo):
        """Testa busca de dados com sucesso"""
        # Arrange
        fetch_service.batch_repo = mock_batch_repo
        fetch_service.audit_repo = mock_audit_repo

        batch_id = "test-batch-123"
        mock_batch_repo.create_batch.return_value = batch_id
        mock_batch_repo.get_batch.return_value = {
            'batch_id': batch_id,
            'transactions': [{'id': 1, 'value': 100}],
            'total_records': 1
        }

        # Act
        with patch.object(fetch_service, '_call_api', return_value=[{'id': 1, 'value': 100}]):
            result = fetch_service.fetch_data("AP", "2024-01")

        # Assert
        assert result['batch_id'] == batch_id
        assert result['status'] == 'completed'
        assert result['total_records'] == 1
        mock_batch_repo.create_batch.assert_called_once()
        mock_audit_repo.log_import_start.assert_called_once()

    def test_fetch_data_api_error(self, fetch_service, mock_batch_repo, mock_audit_repo):
        """Testa busca de dados com erro na API"""
        # Arrange
        fetch_service.batch_repo = mock_batch_repo
        fetch_service.audit_repo = mock_audit_repo

        batch_id = "test-batch-123"
        mock_batch_repo.create_batch.return_value = batch_id

        # Act
        with patch.object(fetch_service, '_call_api', side_effect=Exception("API Error")):
            result = fetch_service.fetch_data("AP", "2024-01")

        # Assert
        assert result['batch_id'] == batch_id
        assert result['status'] == 'failed'
        assert "API Error" in result['message']
        mock_audit_repo.log_import_error.assert_called_once()

    def test_call_api_placeholder(self, fetch_service):
        """Testa chamada da API (placeholder)"""
        # Act
        transactions = fetch_service._call_api("AP", "2024-01")

        # Assert
        assert isinstance(transactions, list)
        assert len(transactions) == 1
        assert transactions[0]['category'] == 'accounts_payable'