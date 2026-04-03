import pytest
import pandas as pd
from unittest.mock import Mock, patch
from pathlib import Path
import tempfile
import os

from app.services.import_service import ImportService
from app.repositories.batch_repository import BatchRepository
from app.repositories.config_repository import ConfigRepository
from app.repositories.audit_repository import AuditRepository


class TestImportService:
    """Testes para ImportService"""

    @pytest.fixture
    def import_service(self):
        """Fixture para ImportService"""
        return ImportService()

    @pytest.fixture
    def sample_csv_data(self):
        """Dados CSV de exemplo"""
        return pd.DataFrame({
            'Data Pagamento': ['2024-01-15', '2024-01-20'],
            'Empresa': ['Empresa A', 'Empresa B'],
            'Valor Local': [1000.50, 2000.75]
        })

    @pytest.fixture
    def temp_csv_file(self, sample_csv_data):
        """Arquivo CSV temporário"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            sample_csv_data.to_csv(f, index=False)
            temp_path = f.name

        yield temp_path

        # Cleanup
        os.unlink(temp_path)

    def test_import_file_success(self, import_service, temp_csv_file, sample_csv_data):
        """Testa importação de arquivo com sucesso"""
        # Act
        result = import_service.import_file(temp_csv_file, "AP", "2024-01")

        # Assert
        assert result['status'] == 'completed'
        assert result['total_records'] == 2
        assert 'batch_id' in result

    def test_import_file_invalid_extension(self, import_service):
        """Testa importação com extensão inválida"""
        # Act & Assert
        with pytest.raises(ValueError, match="Tipo de arquivo não suportado"):
            import_service.import_file("test.txt", "AP")

    def test_import_file_not_found(self, import_service):
        """Testa importação de arquivo inexistente"""
        # Act & Assert
        with pytest.raises(FileNotFoundError):
            import_service.import_file("nonexistent.csv", "AP")

    def test_prepare_transactions(self, import_service):
        """Testa preparação de transações"""
        # Arrange
        df = pd.DataFrame({
            'date': [pd.Timestamp('2024-01-15')],
            'company': ['Test Company'],
            'fees': [1000.0]
        })
        batch_id = "test-batch"
        period = "2024-01"

        # Act
        transactions = import_service._prepare_transactions(df, batch_id, period)

        # Assert
        assert len(transactions) == 1
        assert transactions[0]['batch_id'] == batch_id
        assert transactions[0]['period'] == period
        assert 'hash' in transactions[0]
        assert transactions[0]['is_active'] is True