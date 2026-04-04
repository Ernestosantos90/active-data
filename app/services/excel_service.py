from pathlib import Path
from typing import Dict, Any, List, Hashable

from ..core.logger import log
from ..engines.openpyxl_engine import OpenPyXLEngine
from ..core.config import settings
from ..core.constants import EXCEL_SHEETS


class ExcelService:
    """Serviço de manipulação Excel"""

    def __init__(self):
        self.engine = OpenPyXLEngine()
        self.main_file = settings.spreadsheets_dir / "active_data_main.xlsx"

    def create_main_workbook(self) -> None:
        """Cria workbook principal se não existir"""
        if self.main_file.exists():
            log.info("Workbook principal já existe")
            return

        settings.spreadsheets_dir.mkdir(parents=True, exist_ok=True)

        wb = self.engine.create_workbook()
        self.engine.save_workbook(wb, self.main_file)

        log.info(f"Workbook principal criado: {self.main_file}")

    def update_consolidated_data(
        self, transactions: List[Dict[str, Any]]
    ) -> None:
        """Atualiza aba de dados consolidados"""
        wb = self.engine.load_workbook(self.main_file)
        self.engine.update_consolidated_sheet(wb, transactions)
        self.engine.save_workbook(wb, self.main_file)

        log.info(
            f"Dados consolidados atualizados: {len(transactions)} registros"
        )

    def add_import_log_entry(self, batch_info: Dict[str, Any]) -> None:
        """Adiciona entrada no log de importações"""
        wb = self.engine.load_workbook(self.main_file)
        self.engine.add_import_log(wb, batch_info)
        self.engine.save_workbook(wb, self.main_file)

        log.info("Log de importação atualizado")

    def export_batch_data(
        self, batch_id: str, transactions: List[Dict[str, Any]]
    ) -> Path:
        """Exporta dados do lote para arquivo separado"""
        export_file = settings.spreadsheets_dir / f"batch_{batch_id}.xlsx"

        wb = self.engine.create_workbook()

        # Adiciona dados do lote
        from ..core.constants import EXCEL_COLUMNS

        self.engine.add_data_sheet(
            wb, "Batch_Data", transactions, EXCEL_COLUMNS
        )

        self.engine.save_workbook(wb, export_file)

        log.info(f"Dados do lote exportados: {export_file}")
        return export_file

    def get_sheet_data(self, sheet_name: str) -> List[Dict[Hashable, Any]]:
        """Retorna dados de uma aba específica"""
        if not self.main_file.exists():
            return []

        try:
            import pandas as pd

            df = pd.read_excel(self.main_file, sheet_name=sheet_name)
            return df.to_dict("records")
        except Exception as e:
            log.error(f"Erro ao ler aba {sheet_name}: {e}")
            return []

    def validate_workbook_structure(self) -> bool:
        """Valida estrutura do workbook"""
        if not self.main_file.exists():
            return False

        wb = self.engine.load_workbook(self.main_file)

        required_sheets = list(EXCEL_SHEETS.values())
        existing_sheets = wb.sheetnames

        missing_sheets = set(required_sheets) - set(existing_sheets)

        if missing_sheets:
            log.warning(f"Abas faltando no workbook: {missing_sheets}")
            return False

        return True
