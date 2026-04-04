from fastapi import APIRouter, Depends, HTTPException

from ...schemas.fetch_schema import FetchRequest, FetchResponse
from ...services.fetch_service import FetchService
from ...services.consolidation_service import ConsolidationService
from ...services.excel_service import ExcelService
from ...services.audit_service import AuditService
from ...core.logger import log

router = APIRouter()


@router.post("/fetch", response_model=FetchResponse)
async def fetch_data(
    request: FetchRequest,
    fetch_service: FetchService = Depends(),
    consolidation_service: ConsolidationService = Depends(),
    excel_service: ExcelService = Depends(),
    audit_service: AuditService = Depends(),
):
    """Busca dados via API"""

    try:
        # Busca dados
        fetch_result = fetch_service.fetch_data(
            category=request.category,
            period=request.period,
            start_date=request.start_date,
            end_date=request.end_date,
        )

        if fetch_result["status"] == "failed":
            raise HTTPException(
                status_code=500, detail=fetch_result["message"]
            )

        # Consolida dados
        consolidation_service.consolidate_batch(fetch_result["batch_id"])

        # Atualiza Excel
        batch_data = fetch_service.batch_repo.get_batch(
            fetch_result["batch_id"]
        )
        if batch_data and batch_data.get("transactions"):
            excel_service.update_consolidated_data(batch_data["transactions"])
            excel_service.add_import_log_entry(
                {
                    "batch_id": fetch_result["batch_id"],
                    "import_date": batch_data["import_date"],
                    "source_type": "api",
                    "total_records": batch_data["total_records"],
                    "status": "completed",
                    "period": request.period,
                }
            )

        # Registra auditoria
        audit_service.log_operation(
            "api_fetch_completed",
            {
                "batch_id": fetch_result["batch_id"],
                "category": request.category,
                "records": fetch_result["total_records"],
            },
        )

        return FetchResponse(
            batch_id=fetch_result["batch_id"],
            status=fetch_result["status"],
            total_records=fetch_result["total_records"],
            message=fetch_result["message"],
        )

    except HTTPException:
        raise
    except Exception as e:
        log.error(f"Erro no fetch: {e}")
        audit_service.log_operation(
            "api_fetch_error", {"error": str(e)}, level="ERROR"
        )
        raise HTTPException(status_code=500, detail=str(e))
