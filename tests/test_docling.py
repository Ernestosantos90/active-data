import pytest
from unittest.mock import Mock, patch
from pathlib import Path
import tempfile

from app.services.docling_service import DoclingService
from app.engines.docling_engine import DoclingEngine


class TestDoclingService:
    """Testes para DoclingService"""

    @pytest.fixture
    def docling_service(self):
        """Fixture para DoclingService"""
        return DoclingService()

    @pytest.fixture
    def mock_engine(self):
        """Mock para DoclingEngine"""
        return Mock(spec=DoclingEngine)

    @pytest.fixture
    def temp_text_file(self):
        """Arquivo de texto temporário"""
        content = """
        Relatório Financeiro
        Data: 2024-01-15
        Empresa: Test Company
        Valor: R$ 1.000,50
        """
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
            f.write(content)
            temp_path = f.name

        yield temp_path

        # Cleanup
        Path(temp_path).unlink(missing_ok=True)

    def test_process_document_success(self, docling_service, mock_engine, temp_text_file):
        """Testa processamento de documento com sucesso"""
        # Arrange
        docling_service.engine = mock_engine

        mock_document_data = {
            'text': 'Documento processado',
            'metadata': {'pages': 1},
            'file_path': temp_text_file
        }
        mock_engine.process_document.return_value = mock_document_data

        # Act
        result = docling_service.process_document(temp_text_file)

        # Assert
        assert result == mock_document_data
        mock_engine.process_document.assert_called_once_with(Path(temp_text_file))

    def test_process_document_file_not_found(self, docling_service):
        """Testa processamento de arquivo inexistente"""
        # Act & Assert
        with pytest.raises(FileNotFoundError):
            docling_service.process_document("nonexistent.pdf")

    def test_extract_financial_data(self, docling_service, mock_engine):
        """Testa extração de dados financeiros"""
        # Arrange
        docling_service.engine = mock_engine

        document_data = {
            'text': 'Texto do documento',
            'metadata': {}
        }

        financial_data = [
            {'date': '2024-01-15', 'value': 1000.50}
        ]

        mock_engine.extract_financial_data.return_value = financial_data

        # Act
        result = docling_service.extract_financial_data(document_data)

        # Assert
        assert result == financial_data
        mock_engine.extract_financial_data.assert_called_once_with(document_data)

    def test_process_and_import_success(self, docling_service, mock_engine, temp_text_file):
        """Testa processamento e importação com sucesso"""
        # Arrange
        docling_service.engine = mock_engine

        mock_engine.process_document.return_value = {
            'text': 'Documento',
            'metadata': {},
            'file_path': temp_text_file
        }

        mock_engine.extract_financial_data.return_value = [
            {'date': '2024-01-15', 'value': 1000.50}
        ]

        # Act
        result = docling_service.process_and_import(temp_text_file, "AP")

        # Assert
        assert result['status'] == 'processed'
        assert result['extracted_records'] == 1
        assert 'Documento processado' in result['message']

    def test_process_and_import_no_data(self, docling_service, mock_engine, temp_text_file):
        """Testa processamento sem dados extraídos"""
        # Arrange
        docling_service.engine = mock_engine

        mock_engine.process_document.return_value = {
            'text': 'Documento vazio',
            'metadata': {},
            'file_path': temp_text_file
        }

        mock_engine.extract_financial_data.return_value = []  # Sem dados

        # Act
        result = docling_service.process_and_import(temp_text_file, "AP")

        # Assert
        assert result['status'] == 'no_data'
        assert result['extracted_records'] == 0
        assert 'Nenhum dado financeiro encontrado' in result['message']