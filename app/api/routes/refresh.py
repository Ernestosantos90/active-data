from fastapi import APIRouter, Depends, HTTPException

from ...schemas.response_schema import StandardResponse
from ...services.consolidation_service import ConsolidationService
from ...services.excel_service import ExcelService
from ...services.audit_service import AuditService
from ...repositories.batch_repository import BatchRepository
from ...core.logger import log

router = APIRouter()


@router.post("/refresh", response_model=StandardResponse)
async def refresh_data(
    batch_id: str = None,
    consolidation_service: ConsolidationService = Depends(),
    excel_service: ExcelService = Depends(),
    audit_service: AuditService = Depends(),
    batch_repo: BatchRepository = Depends(),
):
    """Atualização manual dos dados"""

    try:
        if batch_id:
            # Atualiza lote específico
            result = consolidation_service.consolidate_batch(batch_id)
            message = f"Lote {batch_id} atualizado: {result['consolidated_records']} registros"
        else:
            # Reconsolida todos os lotes pendentes
            pending_batches = batch_repo.list_batches(status="completed")
            total_consolidated = 0

            for batch in pending_batches:
                if batch["status"] == "completed":
                    result = consolidation_service.consolidate_batch(
                        batch["batch_id"]
                    )
                    total_consolidated += result["consolidated_records"]

            message = f"Reconsolidação concluída: {total_consolidated} registros de {len(pending_batches)} lotes"

        # Registra auditoria
        audit_service.log_operation("manual_refresh", {"batch_id": batch_id})

        return StandardResponse(success=True, message=message)

    except Exception as e:
        log.error(f"Erro no refresh: {e}")
        audit_service.log_operation(
            "refresh_error", {"error": str(e)}, level="ERROR"
        )
        raise HTTPException(status_code=500, detail=str(e))
