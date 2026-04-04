from typing import List, Dict, Any, Tuple, Hashable

from ..core.logger import log
from ..engines.pandas_engine import PandasEngine
from ..repositories.excel_repository import ExcelRepository
from ..repositories.batch_repository import BatchRepository
from ..repositories.audit_repository import AuditRepository


class ConsolidationService:
    """Serviço de consolidação de dados"""

    def __init__(self):
        self.pandas_engine = PandasEngine()
        self.excel_repo = ExcelRepository()
        self.batch_repo = BatchRepository()
        self.audit_repo = AuditRepository()

    def consolidate_batch(self, batch_id: str) -> Dict[str, Any]:
        """
        Consolida dados do lote com base existente

        Args:
            batch_id: ID do lote a consolidar

        Returns:
            Dict com resultado da consolidação
        """
        # Carrega dados do lote
        batch_data = self.batch_repo.get_batch(batch_id)
        if not batch_data:
            raise ValueError(f"Lote não encontrado: {batch_id}")

        new_transactions = batch_data.get("transactions", [])
        if not new_transactions:
            return {
                "batch_id": batch_id,
                "status": "completed",
                "consolidated_records": 0,
                "conflicts": 0,
                "message": "Nenhum dado para consolidar",
            }

        # Carrega dados existentes
        existing_df = self.excel_repo.load_main_data()

        # Converte novas transações para DataFrame
        self.pandas_engine.consolidate_data.__self__.data = None  # Reset
        # Na verdade, vamos trabalhar com listas de dict

        # Aplica regras de consolidação
        consolidated_data, conflicts = self._apply_consolidation_rules(
            existing_df.to_dict("records") if not existing_df.empty else [],
            new_transactions,
        )

        # Salva backup
        self.excel_repo.backup_main_file()

        # Salva dados consolidados
        import pandas as pd

        consolidated_df = pd.DataFrame(consolidated_data)
        self.excel_repo.save_main_data(consolidated_df)

        # Registra auditoria
        self.audit_repo.log_consolidation(
            batch_id, len(consolidated_data), len(conflicts)
        )

        # Log de conflitos
        for conflict in conflicts:
            if conflict["type"] == "duplicate":
                self.audit_repo.log_duplicate_found(batch_id, conflict["hash"])

        return {
            "batch_id": batch_id,
            "status": "completed",
            "consolidated_records": len(consolidated_data),
            "conflicts": len(conflicts),
            "message": f"Consolidação concluída: {len(consolidated_data)} registros, {len(conflicts)} conflitos",
        }

    def _apply_consolidation_rules(
        self, existing: List[Dict[Hashable, Any]], new: List[Dict[str, Any]]
    ) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
        """
        Aplica regras de consolidação

        Regras:
        - Novos períodos: adicionar
        - Mesmo período: adicionar novos registros
        - Duplicatas: ignorar
        - Conflitos: marcar para revisão
        """
        consolidated = existing.copy()
        conflicts = []

        # Cria índice de hashes existentes para busca rápida
        existing_hashes = {tx.get("hash") for tx in existing if tx.get("hash")}

        for new_tx in new:
            new_hash = new_tx.get("hash")

            if new_hash in existing_hashes:
                # Duplicata - ignora
                conflicts.append(
                    {
                        "type": "duplicate",
                        "hash": new_hash,
                        "transaction": new_tx,
                    }
                )
                continue

            # Verifica se é mesmo período (lógica adicional pode ser implementada)
            # Por enquanto, adiciona todos os novos registros

            consolidated.append(new_tx)

        log.info(
            f"Consolidação aplicada: {len(consolidated)} total, {len(conflicts)} conflitos"
        )
        return consolidated, conflicts
