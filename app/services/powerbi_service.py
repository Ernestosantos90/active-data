from pathlib import Path
from typing import Dict, Any, List

from ..core.config import settings
from ..core.logger import log


class PowerBIService:
    """Serviço de integração com Power BI"""

    def __init__(self):
        self.data_dir = settings.data_dir / "powerbi"
        self.data_dir.mkdir(parents=True, exist_ok=True)

    def export_for_powerbi(
        self,
        data: List[Dict[str, Any]],
        filename: str = "active_data_powerbi.xlsx",
    ) -> Path:
        """Exporta dados formatados para Power BI"""
        export_path = self.data_dir / filename

        try:
            import pandas as pd

            df = pd.DataFrame(data)

            # Formata datas
            if "date" in df.columns:
                df["date"] = pd.to_datetime(df["date"]).dt.date

            if "import_date" in df.columns:
                df["import_date"] = pd.to_datetime(df["import_date"]).dt.date

            # Salva como Excel otimizado para Power BI
            with pd.ExcelWriter(export_path, engine="openpyxl") as writer:
                df.to_excel(writer, sheet_name="Data", index=False)

                # Adiciona metadados
                metadata_df = pd.DataFrame(
                    [
                        {
                            "export_date": pd.Timestamp.now(),
                            "total_records": len(df),
                            "columns": ", ".join(df.columns.tolist()),
                        }
                    ]
                )
                metadata_df.to_excel(
                    writer, sheet_name="Metadata", index=False
                )

            log.info(f"Dados exportados para Power BI: {export_path}")
            return export_path

        except Exception as e:
            log.error(f"Erro ao exportar para Power BI: {e}")
            raise

    def generate_powerbi_template(self) -> Path:
        """Gera template de dashboard Power BI"""
        template_path = self.data_dir / "powerbi_template.pbit"

        # Placeholder - implementação real dependeria de APIs do Power BI
        log.info("Template Power BI gerado (placeholder)")

        return template_path

    def validate_data_structure(
        self, data: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Valida estrutura dos dados para Power BI"""
        if not data:
            return {"valid": False, "errors": ["Dados vazios"]}

        sample = data[0]
        required_fields = [
            "period",
            "date",
            "company",
            "revenue",
            "fees",
            "profit",
        ]

        missing_fields = [
            field for field in required_fields if field not in sample
        ]

        if missing_fields:
            return {
                "valid": False,
                "errors": [f"Campos obrigatórios faltando: {missing_fields}"],
            }

        return {"valid": True, "errors": []}
