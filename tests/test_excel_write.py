import pytest
import pandas as pd
from unittest.mock import Mock, patch
from pathlib import Path
import tempfile
import os

from app.services.excel_service import ExcelService
from app.engines.openpyxl_engine import OpenPyXLEngine


class TestExcelService:
    """Testes para ExcelService"""

    @pytest.fixture
    def excel_service(self):
        """Fixture para ExcelService"""
        return ExcelService()

    def test_create_main_workbook(self, excel_service, tmp_path):
        """Testa criação do workbook principal"""
        # Arrange
        temp_file = tmp_path / "test_main.xlsx"
        excel_service.main_file = temp_file

        # Act
        excel_service.create_main_workbook()

        # Assert
        assert temp_file.exists()
        wb = excel_service.engine.load_workbook(temp_file)
        expected_sheets = ['Base_Consolidada', 'Importacoes_Log', 'Historico_Lotes', 'Conflitos']
        assert all(sheet in wb.sheetnames for sheet in expected_sheets)

    def test_update_consolidated_data(self, excel_service, tmp_path):
        """Testa atualização de dados consolidados"""
        # Arrange
        temp_file = tmp_path / "test_main.xlsx"
        excel_service.main_file = temp_file
        excel_service.create_main_workbook()

        transactions = [
            {
                'period': '2024-01',
                'date': '2024-01-15',
                'company': 'Test Company',
                'revenue': 1000.0,
                'fees': 100.0,
                'profit': 900.0
            }
        ]

        # Act
        excel_service.update_consolidated_data(transactions)

        # Assert
        wb = excel_service.engine.load_workbook(temp_file)
        ws = wb['Base_Consolidada']

        # Verifica se dados foram adicionados
        assert ws['A2'].value == '2024-01'  # period
        assert ws['B2'].value == '2024-01-15'  # date
        assert ws['C2'].value == 'Test Company'  # company

    def test_add_import_log_entry(self, excel_service, tmp_path):
        """Testa adição de entrada no log de importações"""
        # Arrange
        temp_file = tmp_path / "test_main.xlsx"
        excel_service.main_file = temp_file
        excel_service.create_main_workbook()

        batch_info = {
            'batch_id': 'test-batch-123',
            'import_date': '2024-01-15 10:00:00',
            'source_type': 'file',
            'total_records': 100,
            'status': 'completed',
            'period': '2024-01'
        }

        # Act
        excel_service.add_import_log_entry(batch_info)

        # Assert
        wb = excel_service.engine.load_workbook(temp_file)
        ws = wb['Importacoes_Log']

        # Verifica se log foi adicionado
        assert ws['A2'].value == 'test-batch-123'
        assert ws['B2'].value == '2024-01-15 10:00:00'
        assert ws['C2'].value == 'file'

    def test_validate_workbook_structure_valid(self, excel_service, tmp_path):
        """Testa validação de estrutura válida"""
        # Arrange
        temp_file = tmp_path / "test_main.xlsx"
        excel_service.main_file = temp_file
        excel_service.create_main_workbook()

        # Act
        is_valid = excel_service.validate_workbook_structure()

        # Assert
        assert is_valid is True

    def test_validate_workbook_structure_invalid(self, excel_service, tmp_path):
        """Testa validação de estrutura inválida"""
        # Arrange
        temp_file = tmp_path / "test_main.xlsx"
        excel_service.main_file = temp_file
        # Não cria workbook, arquivo não existe

        # Act
        is_valid = excel_service.validate_workbook_structure()

        # Assert
        assert is_valid is False