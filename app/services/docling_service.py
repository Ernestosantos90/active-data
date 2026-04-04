from pathlib import Path
from typing import Dict, Any, List, Optional

from ..core.logger import log
from ..engines.docling_engine import DoclingEngine


class DoclingService:
    """Serviço de processamento de documentos com Docling"""

    def __init__(self):
        self.engine = DoclingEngine()

    def process_document(self, file_path: str) -> Optional[Dict[str, Any]]:
        """Processa documento e extrai dados"""
        file_path_obj = Path(file_path)

        if not file_path_obj.exists():
            raise FileNotFoundError(f"Documento não encontrado: {file_path}")

        try:
            result = self.engine.process_document(file_path_obj)

            if result:
                log.info(f"Documento processado: {file_path}")
                return result
            else:
                log.warning(
                    f"Falha no processamento do documento: {file_path}"
                )
                return None

        except Exception as e:
            log.error(f"Erro no processamento do documento {file_path}: {e}")
            raise

    def extract_financial_tables(
        self, document_data: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """Extrai tabelas financeiras do documento"""
        try:
            tables = self.engine.extract_tables(document_data)
            log.info(f"Tabelas extraídas: {len(tables)}")
            return tables
        except Exception as e:
            log.error(f"Erro na extração de tabelas: {e}")
            return []

    def extract_financial_data(
        self, document_data: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """Extrai dados financeiros estruturados"""
        try:
            data = self.engine.extract_financial_data(document_data)
            log.info(f"Dados financeiros extraídos: {len(data)} registros")
            return data
        except Exception as e:
            log.error(f"Erro na extração de dados financeiros: {e}")
            return []

    def process_and_import(
        self, file_path: str, category: str
    ) -> Dict[str, Any]:
        """Processa documento e importa dados extraídos"""
        # Processa documento
        doc_data = self.process_document(file_path)
        if not doc_data:
            raise ValueError("Falha no processamento do documento")

        # Extrai dados
        financial_data = self.extract_financial_data(doc_data)

        if not financial_data:
            return {
                "status": "no_data",
                "message": "Nenhum dado financeiro encontrado no documento",
                "extracted_records": 0,
            }

        # Aqui seria integrada com o serviço de importação
        # Por enquanto, retorna apenas os dados extraídos

        log.info(
            f"Documento processado e dados extraídos: {len(financial_data)} registros"
        )

        return {
            "status": "processed",
            "message": f"Documento processado: {len(financial_data)} registros extraídos",
            "extracted_records": len(financial_data),
            "data": financial_data,
        }
