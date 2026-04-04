from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from pathlib import Path
from typing import Dict, Any, List

from ..core.logger import log
from ..core.constants import EXCEL_SHEETS


class OpenPyXLEngine:
    """Engine de manipulação Excel com OpenPyXL"""

    def __init__(self):
        pass

    def create_workbook(self) -> Workbook:
        """Cria novo workbook com abas padrão"""
        wb = Workbook()

        # Remove aba padrão
        wb.remove(wb.active)

        # Cria abas
        for sheet_name in EXCEL_SHEETS.values():
            wb.create_sheet(sheet_name)

        return wb

    def load_workbook(self, file_path: Path) -> Workbook:
        """Carrega workbook existente"""
        try:
            wb = load_workbook(file_path)
            log.info(f"Workbook carregado: {file_path}")
            return wb
        except Exception as e:
            log.error(f"Erro ao carregar workbook {file_path}: {e}")
            raise

    def save_workbook(self, wb: Workbook, file_path: Path) -> None:
        """Salva workbook"""
        try:
            wb.save(file_path)
            log.info(f"Workbook salvo: {file_path}")
        except Exception as e:
            log.error(f"Erro ao salvar workbook {file_path}: {e}")
            raise

    def add_data_sheet(
        self,
        wb: Workbook,
        sheet_name: str,
        data: List[Dict[str, Any]],
        headers: List[str],
    ) -> None:
        """Adiciona dados a uma aba"""
        if sheet_name not in wb.sheetnames:
            wb.create_sheet(sheet_name)

        ws = wb[sheet_name]

        # Adiciona headers
        for col_num, header in enumerate(headers, 1):
            cell = ws.cell(row=1, column=col_num, value=header)
            cell.font = Font(bold=True)
            cell.fill = PatternFill(
                start_color="CCCCCC", end_color="CCCCCC", fill_type="solid"
            )

        # Adiciona dados
        for row_num, row_data in enumerate(data, 2):
            for col_num, header in enumerate(headers, 1):
                value = row_data.get(header, "")
                cell = ws.cell(row=row_num, column=col_num, value=value)

                # Formatação básica
                if isinstance(value, (int, float)):
                    cell.alignment = Alignment(horizontal="right")

        # Ajusta largura das colunas
        for col_num, header in enumerate(headers, 1):
            column_letter = ws.cell(row=1, column=col_num).column_letter
            ws.column_dimensions[column_letter].width = max(
                len(header) + 2, 12
            )

    def update_consolidated_sheet(
        self, wb: Workbook, transactions: List[Dict[str, Any]]
    ) -> None:
        """Atualiza aba de dados consolidados"""
        from ..core.constants import EXCEL_COLUMNS

        # Filtra transações ativas
        active_transactions = [
            t for t in transactions if t.get("is_active", True)
        ]

        self.add_data_sheet(
            wb,
            EXCEL_SHEETS["BASE_CONSOLIDADA"],
            active_transactions,
            EXCEL_COLUMNS,
        )

    def add_import_log(self, wb: Workbook, batch_info: Dict[str, Any]) -> None:
        """Adiciona entrada no log de importações"""
        log_data = [
            {
                "batch_id": batch_info["batch_id"],
                "import_date": batch_info["import_date"],
                "source_type": batch_info["source_type"],
                "total_records": batch_info["total_records"],
                "status": batch_info["status"],
                "period": batch_info.get("period", ""),
            }
        ]

        headers = [
            "batch_id",
            "import_date",
            "source_type",
            "total_records",
            "status",
            "period",
        ]

        # Adiciona ao final da aba
        ws = wb[EXCEL_SHEETS["IMPORTACOES_LOG"]]

        # Verifica se a aba tem headers
        has_headers = (
            ws.max_row > 0 and ws.cell(row=1, column=1).value is not None
        )

        if not has_headers:
            # Adiciona headers se não existirem
            for col_num, header in enumerate(headers, 1):
                cell = ws.cell(row=1, column=col_num, value=header)
                cell.font = Font(bold=True)
                cell.fill = PatternFill(
                    start_color="CCCCCC", end_color="CCCCCC", fill_type="solid"
                )
            start_row = 2
        else:
            start_row = ws.max_row + 1

        for row_num, row_data in enumerate(log_data, start_row):
            for col_num, header in enumerate(headers, 1):
                value = row_data.get(header, "")
                ws.cell(row=row_num, column=col_num, value=value)
