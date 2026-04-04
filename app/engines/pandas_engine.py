import pandas as pd
from typing import List, Dict, Any
from pathlib import Path

from ..core.logger import log
from ..utils.normalize_utils import normalize_transaction_data


class PandasEngine:
    """Engine de processamento com Pandas"""

    def __init__(self):
        self.data = None

    def load_csv(self, file_path: Path, **kwargs) -> pd.DataFrame:
        """Carrega dados de CSV"""
        try:
            df = pd.read_csv(file_path, **kwargs)
            log.info(f"CSV carregado: {file_path} - {len(df)} registros")
            return df
        except Exception as e:
            log.error(f"Erro ao carregar CSV {file_path}: {e}")
            raise

    def load_excel(
        self, file_path: Path, sheet_name: str = 0, **kwargs
    ) -> pd.DataFrame:
        """Carrega dados de Excel"""
        try:
            df = pd.read_excel(file_path, sheet_name=sheet_name, **kwargs)
            log.info(f"Excel carregado: {file_path} - {len(df)} registros")
            return df
        except Exception as e:
            log.error(f"Erro ao carregar Excel {file_path}: {e}")
            raise

    def normalize_dataframe(
        self, df: pd.DataFrame, mapping: Dict[str, str]
    ) -> pd.DataFrame:
        """Normaliza DataFrame conforme mapeamento"""
        normalized_df = df.copy()

        # Renomeia colunas
        normalized_df = normalized_df.rename(columns=mapping)

        # Aplica normalização linha por linha
        normalized_rows = []
        for _, row in normalized_df.iterrows():
            normalized_row = normalize_transaction_data(row.to_dict())
            normalized_rows.append(normalized_row)

        return pd.DataFrame(normalized_rows)

    def consolidate_data(
        self,
        existing_df: pd.DataFrame,
        new_df: pd.DataFrame,
        key_columns: List[str],
    ) -> tuple[pd.DataFrame, List[Dict[str, Any]]]:
        """
        Consolida dados seguindo regras de negócio

        Returns:
            Tuple[consolidated_dataframe, conflicts_list]
        """
        conflicts = []

        # Mescla DataFrames
        consolidated = pd.concat([existing_df, new_df], ignore_index=True)

        # Remove duplicatas baseadas nas colunas chave
        consolidated = consolidated.drop_duplicates(
            subset=key_columns, keep="first"
        )

        # Identifica conflitos (por enquanto, apenas duplicatas)
        # Pode ser expandido para detectar inconsistências

        log.info(
            f"Consolidação concluída: {len(consolidated)} registros totais"
        )

        return consolidated, conflicts

    def export_to_excel(
        self,
        df: pd.DataFrame,
        file_path: Path,
        sheet_name: str = "Base_Consolidada",
    ) -> None:
        """Exporta DataFrame para Excel"""
        try:
            with pd.ExcelWriter(file_path, engine="openpyxl") as writer:
                df.to_excel(writer, sheet_name=sheet_name, index=False)
            log.info(f"Dados exportados para Excel: {file_path}")
        except Exception as e:
            log.error(f"Erro ao exportar para Excel {file_path}: {e}")
            raise
