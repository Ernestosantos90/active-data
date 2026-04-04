from fastapi import APIRouter, Depends, HTTPException
from typing import Dict, Any

from ...schemas.response_schema import StandardResponse
from ...services.docling_service import DoclingService
from ...services.audit_service import AuditService
from ...core.logger import log

router = APIRouter()


@router.post("/manual/process-document", response_model=StandardResponse)
async def process_document(
    file_path: str,
    category: str = "AP",
    docling_service: DoclingService = Depends(),
    audit_service: AuditService = Depends(),
):
    """Processa documento manualmente com Docling"""

    try:
        result = docling_service.process_and_import(file_path, category)

        # Registra auditoria
        audit_service.log_operation(
            "document_processing",
            {
                "file_path": file_path,
                "category": category,
                "status": result["status"],
                "records": result.get("extracted_records", 0),
            },
        )

        return StandardResponse(
            success=result["status"] == "processed",
            message=result["message"],
            data=result,
        )

    except Exception as e:
        log.error(f"Erro no processamento manual: {e}")
        audit_service.log_operation(
            "document_processing_error", {"error": str(e)}, level="ERROR"
        )
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/manual/export-powerbi", response_model=StandardResponse)
async def export_for_powerbi(
    data: Dict[str, Any],
    filename: str = "active_data_powerbi.xlsx",
    audit_service: AuditService = Depends(),
):
    """Exporta dados para Power BI"""

    try:
        from ...services.powerbi_service import PowerBIService

        powerbi_service = PowerBIService()

        # Valida estrutura
        validation = powerbi_service.validate_data_structure(
            data.get("transactions", [])
        )
        if not validation["valid"]:
            raise ValueError(f"Estrutura inválida: {validation['errors']}")

        # Exporta
        export_path = powerbi_service.export_for_powerbi(
            data["transactions"], filename
        )

        # Registra auditoria
        audit_service.log_operation(
            "powerbi_export",
            {
                "filename": filename,
                "records": len(data.get("transactions", [])),
                "path": str(export_path),
            },
        )

        return StandardResponse(
            success=True,
            message=f"Dados exportados para Power BI: {export_path}",
            data={"export_path": str(export_path)},
        )

    except Exception as e:
        log.error(f"Erro na exportação Power BI: {e}")
        audit_service.log_operation(
            "powerbi_export_error", {"error": str(e)}, level="ERROR"
        )
        raise HTTPException(status_code=500, detail=str(e))
