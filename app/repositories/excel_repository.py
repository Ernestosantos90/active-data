import pandas as pd
from pathlib import Path
from typing import Dict, Any, Optional

from ..core.config import settings
from ..core.logger import log
from ..core.constants import EXCEL_SHEETS


class ExcelRepository:
    """Repositório para operações Excel"""

    def __init__(self):
        self.main_file = settings.spreadsheets_dir / "active_data_main.xlsx"
        self.template_file = (
            settings.spreadsheets_dir
            / "templates"
            / "active_data_template.xlsx"
        )

    def load_main_data(self) -> pd.DataFrame:
        """Carrega dados da planilha principal"""
        if not self.main_file.exists():
            log.warning(f"Arquivo principal não encontrado: {self.main_file}")
            return pd.DataFrame()

        try:
            df = pd.read_excel(
                self.main_file, sheet_name=EXCEL_SHEETS["BASE_CONSOLIDADA"]
            )
            log.info(f"Dados principais carregados: {len(df)} registros")
            return df
        except Exception as e:
            log.error(f"Erro ao carregar dados principais: {e}")
            return pd.DataFrame()

    def save_main_data(self, df: pd.DataFrame) -> None:
        """Salva dados na planilha principal"""
        settings.spreadsheets_dir.mkdir(parents=True, exist_ok=True)

        try:
            with pd.ExcelWriter(self.main_file, engine="openpyxl") as writer:
                df.to_excel(
                    writer,
                    sheet_name=EXCEL_SHEETS["BASE_CONSOLIDADA"],
                    index=False,
                )

                # Adiciona abas vazias se não existirem
                workbook = writer.book
                for sheet_name in EXCEL_SHEETS.values():
                    if sheet_name not in workbook.sheetnames:
                        workbook.create_sheet(sheet_name)

            log.info(f"Dados principais salvos: {len(df)} registros")
        except Exception as e:
            log.error(f"Erro ao salvar dados principais: {e}")
            raise

    def backup_main_file(self) -> Optional[Path]:
        """Faz backup do arquivo principal"""
        if not self.main_file.exists():
            return None

        import shutil
        from datetime import datetime

        backup_dir = settings.backup_dir
        backup_dir.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_file = backup_dir / f"active_data_main_{timestamp}.xlsx"

        try:
            shutil.copy2(self.main_file, backup_file)
            log.info(f"Backup criado: {backup_file}")
            return backup_file
        except Exception as e:
            log.error(f"Erro ao criar backup: {e}")
            return None

    def get_import_history(self) -> pd.DataFrame:
        """Carrega histórico de importações"""
        if not self.main_file.exists():
            return pd.DataFrame()

        try:
            df = pd.read_excel(
                self.main_file, sheet_name=EXCEL_SHEETS["IMPORTACOES_LOG"]
            )
            return df
        except Exception as e:
            log.warning(f"Erro ao carregar histórico de importações: {e}")
            return pd.DataFrame()

    def add_import_record(self, import_data: Dict[str, Any]) -> None:
        """Adiciona registro de importação"""
        history_df = self.get_import_history()

        # Adiciona novo registro
        new_record = pd.DataFrame([import_data])
        updated_history = pd.concat(
            [history_df, new_record], ignore_index=True
        )

        try:
            with pd.ExcelWriter(
                self.main_file,
                engine="openpyxl",
                mode="a",
                if_sheet_exists="replace",
            ) as writer:
                updated_history.to_excel(
                    writer,
                    sheet_name=EXCEL_SHEETS["IMPORTACOES_LOG"],
                    index=False,
                )
            log.info("Registro de importação adicionado")
        except Exception as e:
            log.error(f"Erro ao adicionar registro de importação: {e}")
