import gspread
from oauth2client.service_account import ServiceAccountCredentials
from typing import Optional, List, Dict, Any
import logging

logger = logging.getLogger(__name__)

class GoogleSheetsService:
    """Serviço de conexão com Google Sheets"""

    def __init__(self, credentials_file: str, spreadsheet_id: Optional[str] = None):
        self.credentials_file = credentials_file
        self.spreadsheet_id = spreadsheet_id
        self.client = None
        self.sheet = None

    def connect(self) -> bool:
        """Testa conexão com Google Sheets"""
        try:
            scope = [
                'https://spreadsheets.google.com/feeds',
                'https://www.googleapis.com/auth/drive'
            ]
            creds = ServiceAccountCredentials.from_json_keyfile_name(
                self.credentials_file, scope
            )
            self.client = gspread.authorize(creds)
            logger.info("Conexão com Google Sheets estabelecida com sucesso")
            return True
        except Exception as e:
            logger.error(f"Erro ao conectar com Google Sheets: {e}")
            return False

    def open_spreadsheet(self, spreadsheet_id: str) -> bool:
        """Abre uma planilha específica"""
        if not self.client:
            return False

        try:
            self.sheet = self.client.open_by_key(spreadsheet_id)
            self.spreadsheet_id = spreadsheet_id
            logger.info(f"Planilha {spreadsheet_id} aberta com sucesso")
            return True
        except Exception as e:
            logger.error(f"Erro ao abrir planilha: {e}")
            return False

    def get_sheet_data(self, sheet_name: str) -> Optional[List[Dict[str, Any]]]:
        """Lê dados de uma aba específica"""
        if not self.sheet:
            return None

        try:
            worksheet = self.sheet.worksheet(sheet_name)
            data = worksheet.get_all_records()
            return data
        except Exception as e:
            logger.error(f"Erro ao ler dados da aba {sheet_name}: {e}")
            return None

    def write_sheet_data(self, sheet_name: str, data: List[List[Any]]) -> bool:
        """Escreve dados em uma aba"""
        if not self.sheet:
            return False

        try:
            worksheet = self.sheet.worksheet(sheet_name)
            worksheet.clear()
            worksheet.append_rows(data)
            logger.info(f"Dados escritos na aba {sheet_name}")
            return True
        except Exception as e:
            logger.error(f"Erro ao escrever dados na aba {sheet_name}: {e}")
            return False

    def list_spreadsheets(self) -> Optional[List[Dict[str, Any]]]:
        """Lista planilhas disponíveis"""
        if not self.client:
            return None

        try:
            spreadsheets = self.client.list_spreadsheet_files()
            return spreadsheets
        except Exception as e:
            logger.error(f"Erro ao listar planilhas: {e}")
            return None