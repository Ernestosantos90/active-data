from pathlib import Path
from typing import Dict, Any, List, Optional

from ..core.logger import log
from ..engines.pandas_engine import PandasEngine
from ..repositories.batch_repository import BatchRepository
from ..repositories.config_repository import ConfigRepository
from ..repositories.audit_repository import AuditRepository
from ..utils.file_utils import is_valid_file_type
from ..utils.hash_utils import generate_transaction_hash
from ..utils.datetime_utils import get_period_from_date


class ImportService:
    """Serviço de importação de dados"""

    ALLOWED_EXTENSIONS = [".csv", ".xlsx", ".xls"]

    def __init__(self):
        self.pandas_engine = PandasEngine()
        self.batch_repo = BatchRepository()
        self.config_repo = ConfigRepository()
        self.audit_repo = AuditRepository()

    def import_file(
        self, file_path: str, category: str, period: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Importa dados de arquivo

        Args:
            file_path: Caminho do arquivo
            category: Categoria dos dados
            period: Período (opcional)

        Returns:
            Dict com resultado da importação
        """
        file_path_obj = Path(file_path)

        # Validações
        if not is_valid_file_type(file_path, self.ALLOWED_EXTENSIONS):
            raise ValueError(
                f"Tipo de arquivo não suportado. Use: {', '.join(self.ALLOWED_EXTENSIONS)}"
            )

        if not file_path_obj.exists():
            raise FileNotFoundError(f"Arquivo não encontrado: {file_path}")

        # Cria lote
        batch_id = self.batch_repo.create_batch(
            source_type="file", source_file=str(file_path_obj), period=period
        )

        try:
            self.audit_repo.log_import_start(batch_id, "file", 0)

            # Carrega dados
            df = self._load_file_data(file_path_obj)

            # Obtém mapeamento
            mapping = self.config_repo.get_data_mapping(category)

            # Normaliza dados
            normalized_df = self.pandas_engine.normalize_dataframe(df, mapping)

            # Converte para lista de dicionários e adiciona campos obrigatórios
            transactions = self._prepare_transactions(
                normalized_df, batch_id, period
            )

            # Adiciona ao lote
            self.batch_repo.add_transactions_to_batch(batch_id, transactions)

            # Atualiza status
            self.batch_repo.update_batch_status(
                batch_id, "completed", processed_records=len(transactions)
            )

            self.audit_repo.log_import_complete(batch_id, len(transactions))

            return {
                "batch_id": batch_id,
                "status": "completed",
                "total_records": len(transactions),
                "message": f"Arquivo importado com sucesso: {len(transactions)} registros",
            }

        except Exception as e:
            error_msg = str(e)
            self.batch_repo.update_batch_status(
                batch_id, "failed", error_message=error_msg
            )
            self.audit_repo.log_import_error(batch_id, error_msg)

            log.error(f"Erro na importação: {error_msg}")
            raise

    def _load_file_data(self, file_path: Path):
        """Carrega dados do arquivo"""
        if file_path.suffix.lower() == ".csv":
            return self.pandas_engine.load_csv(file_path)
        else:
            return self.pandas_engine.load_excel(file_path)

    def _prepare_transactions(
        self, df, batch_id: str, period: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """Prepara transações com campos obrigatórios"""
        from datetime import datetime

        transactions = []

        for _, row in df.iterrows():
            transaction = row.to_dict()

            # Adiciona campos obrigatórios
            transaction.update(
                {
                    "source_file": str(
                        batch_id
                    ),  # usa batch_id como referência
                    "import_date": datetime.now(),
                    "batch_id": batch_id,
                    "is_active": True,
                    "version": 1,
                }
            )

            # Define período se não fornecido
            if not transaction.get("period") and period:
                transaction["period"] = period
            elif not transaction.get("period") and transaction.get("date"):
                transaction["period"] = get_period_from_date(
                    transaction["date"]
                )

            # Gera hash
            transaction["hash"] = generate_transaction_hash(transaction)

            transactions.append(transaction)

        return transactions
