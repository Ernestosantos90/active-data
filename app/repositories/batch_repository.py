import uuid
from datetime import datetime
from typing import List, Dict, Any, Optional

from .file_repository import FileRepository
from ..core.logger import log
from ..core.constants import IMPORT_STATUS


class BatchRepository:
    """Repositório para operações de lote"""

    def __init__(self):
        self.file_repo = FileRepository()

    def create_batch(
        self, source_type: str, source_file: str = None, period: str = None
    ) -> str:
        """Cria novo lote e retorna ID"""
        batch_id = str(uuid.uuid4())

        batch_data = {
            "batch_id": batch_id,
            "source_type": source_type,
            "source_file": source_file,
            "import_date": datetime.now(),
            "period": period,
            "total_records": 0,
            "processed_records": 0,
            "status": IMPORT_STATUS["PENDING"],
            "error_message": None,
            "transactions": [],
        }

        self.file_repo.save_batch_data(batch_id, batch_data)
        log.info(f"Lote criado: {batch_id}")

        return batch_id

    def update_batch_status(
        self,
        batch_id: str,
        status: str,
        processed_records: int = None,
        error_message: str = None,
    ) -> None:
        """Atualiza status do lote"""
        batch_data = self.file_repo.load_batch_data(batch_id)
        if not batch_data:
            log.error(f"Lote não encontrado: {batch_id}")
            return

        batch_data["status"] = status

        if processed_records is not None:
            batch_data["processed_records"] = processed_records

        if error_message:
            batch_data["error_message"] = error_message

        self.file_repo.save_batch_data(batch_id, batch_data)
        log.info(f"Status do lote {batch_id} atualizado: {status}")

    def add_transactions_to_batch(
        self, batch_id: str, transactions: List[Dict[str, Any]]
    ) -> None:
        """Adiciona transações ao lote"""
        batch_data = self.file_repo.load_batch_data(batch_id)
        if not batch_data:
            log.error(f"Lote não encontrado: {batch_id}")
            return

        batch_data["transactions"].extend(transactions)
        batch_data["total_records"] = len(batch_data["transactions"])

        self.file_repo.save_batch_data(batch_id, batch_data)
        log.info(
            f"Transações adicionadas ao lote {batch_id}: {len(transactions)}"
        )

    def get_batch(self, batch_id: str) -> Optional[Dict[str, Any]]:
        """Retorna dados do lote"""
        return self.file_repo.load_batch_data(batch_id)

    def list_batches(self, status: str = None) -> List[Dict[str, Any]]:
        """Lista lotes"""
        batch_files = self.file_repo.list_batch_files()
        batches = []

        for batch_file in batch_files:
            batch_data = self.file_repo.load_batch_data(batch_file)
            if batch_data:
                if status is None or batch_data.get("status") == status:
                    batches.append(batch_data)

        return batches

    def get_batch_transactions(self, batch_id: str) -> List[Dict[str, Any]]:
        """Retorna transações do lote"""
        batch_data = self.get_batch(batch_id)
        if batch_data:
            return batch_data.get("transactions", [])
        return []
