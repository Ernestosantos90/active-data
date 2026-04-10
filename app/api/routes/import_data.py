from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from typing import Optional

from ...schemas.import_schema import ImportResponse
from ...services.import_service import ImportService
from ...services.consolidation_service import ConsolidationService
from ...services.excel_service import ExcelService
from ...services.audit_service import AuditService
from ...api.routes.auth import get_current_user

router = APIRouter()


@router.post("/import", response_model=ImportResponse)
async def import_data(
    file: UploadFile = File(...),
    category: str = "AP",
    period: Optional[str] = None,
    import_service: ImportService = Depends(),
    consolidation_service: ConsolidationService = Depends(),
    excel_service: ExcelService = Depends(),
    audit_service: AuditService = Depends(),
    current_user: dict = Depends(get_current_user),
):
    """Importa dados de arquivo"""

    try:
        # Salva arquivo temporariamente
        temp_path = f"./data/temp/{file.filename}"
        with open(temp_path, "wb") as buffer:
            content = await file.read()
            buffer.write(content)

        # Importa dados
        import_result = import_service.import_file(temp_path, category, period)

        # Consolida dados
        consolidation_service.consolidate_batch(import_result["batch_id"])

        # Atualiza Excel
        batch_data = import_service.batch_repo.get_batch(
            import_result["batch_id"]
        )
        if batch_data and batch_data.get("transactions"):
            excel_service.update_consolidated_data(batch_data["transactions"])
            excel_service.add_import_log_entry(
                {
                    "batch_id": import_result["batch_id"],
                    "import_date": batch_data["import_date"],
                    "source_type": "file",
                    "total_records": batch_data["total_records"],
                    "status": "completed",
                    "period": period,
                }
            )

        # Registra auditoria
        audit_service.log_operation(
            "file_import_completed",
            {
                "batch_id": import_result["batch_id"],
                "file_name": file.filename,
                "category": category,
                "records": import_result["total_records"],
            },
        )

        return ImportResponse(
            batch_id=import_result["batch_id"],
            status=import_result["status"],
            total_records=import_result["total_records"],
            processed_records=import_result["total_records"],
            message=import_result["message"],
        )

    except Exception as e:
        log.error(f"Erro na importação: {e}")
        audit_service.log_operation(
            "file_import_error", {"error": str(e)}, level="ERROR"
        )
        raise HTTPException(status_code=500, detail=str(e))
