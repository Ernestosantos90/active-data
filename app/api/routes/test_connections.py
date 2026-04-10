from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional, Dict, Any
import logging

from ...services.google_sheets_service import GoogleSheetsService
from ...services.excel_service import ExcelService
from ...schemas.response_schema import StandardResponse
from ...services.audit_service import AuditService
from ...services.database_service import DatabaseService

logger = logging.getLogger(__name__)

router = APIRouter()

# Modelos de request
class DatabaseConnectionRequest(BaseModel):
    connection_string: str

class GoogleSheetsConnectionRequest(BaseModel):
    credentials_file: str
    spreadsheet_id: Optional[str] = None

class ExcelConnectionRequest(BaseModel):
    file_path: str

@router.post("/test/database", response_model=StandardResponse)
async def test_database_connection(
    request: DatabaseConnectionRequest,
    audit_service: AuditService = Depends()
):
    """Testa conexão com PostgreSQL"""
    try:
        db_service = DatabaseService(request.connection_string)
        success = db_service.connect()

        if success:
            # Testa uma query simples
            result = db_service.execute_query("SELECT version()")
            db_service.disconnect()

            audit_service.log_operation(
                "test_database_connection",
                {"status": "success", "connection_string": request.connection_string[:50] + "..."}
            )

            return StandardResponse(
                success=True,
                message="Conexão com PostgreSQL estabelecida com sucesso",
                data={"version": result[0]["version"] if result and result[0] else None}
            )
        else:
            audit_service.log_operation(
                "test_database_connection",
                {"status": "failed", "connection_string": request.connection_string[:50] + "..."}
            )

            raise HTTPException(
                status_code=500,
                detail="Falha ao conectar com PostgreSQL"
            )

    except Exception as e:
        logger.error(f"Erro no teste de conexão PostgreSQL: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/test/google-sheets", response_model=StandardResponse)
async def test_google_sheets_connection(
    request: GoogleSheetsConnectionRequest,
    audit_service: AuditService = Depends()
):
    """Testa conexão com Google Sheets"""
    try:
        sheets_service = GoogleSheetsService(request.credentials_file)
        success = sheets_service.connect()

        if success:
            spreadsheets = sheets_service.list_spreadsheets()

            audit_service.log_operation(
                "test_google_sheets_connection",
                {"status": "success", "credentials_file": request.credentials_file}
            )

            return StandardResponse(
                success=True,
                message="Conexão com Google Sheets estabelecida com sucesso",
                data={"spreadsheets_count": len(spreadsheets) if spreadsheets else 0}
            )
        else:
            audit_service.log_operation(
                "test_google_sheets_connection",
                {"status": "failed", "credentials_file": request.credentials_file}
            )

            raise HTTPException(
                status_code=500,
                detail="Falha ao conectar com Google Sheets"
            )

    except Exception as e:
        logger.error(f"Erro no teste de conexão Google Sheets: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/test/excel", response_model=StandardResponse)
async def test_excel_connection(
    request: ExcelConnectionRequest,
    excel_service: ExcelService = Depends(),
    audit_service: AuditService = Depends()
):
    """Testa conexão com arquivo Excel"""
    try:
        # Verifica se arquivo existe
        from pathlib import Path
        if not Path(request.file_path).exists():
            raise HTTPException(status_code=404, detail="Arquivo Excel não encontrado")

        # Tenta ler informações básicas
        import pandas as pd
        xl = pd.ExcelFile(request.file_path)
        sheet_names = xl.sheet_names

        audit_service.log_operation(
            "test_excel_connection",
            {"status": "success", "file_path": request.file_path, "sheets": sheet_names}
        )

        return StandardResponse(
            success=True,
            message="Arquivo Excel acessível com sucesso",
            data={"sheet_names": sheet_names}
        )

    except Exception as e:
        logger.error(f"Erro no teste de conexão Excel: {e}")
        audit_service.log_operation(
            "test_excel_connection",
            {"status": "failed", "file_path": request.file_path, "error": str(e)}
        )
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/init/database", response_model=StandardResponse)
async def initialize_database(
    audit_service: AuditService = Depends()
):
    """Inicializa conexão com banco de dados PostgreSQL"""
    try:
        success = db_config.initialize_database(settings.postgres_url)

        if success:
            audit_service.log_operation(
                "initialize_database",
                {"status": "success", "database_url": settings.postgres_url}
            )

            return StandardResponse(
                success=True,
                message="Banco de dados PostgreSQL inicializado com sucesso",
                data={"database_url": settings.postgres_url}
            )
        else:
            audit_service.log_operation(
                "initialize_database",
                {"status": "failed", "database_url": settings.postgres_url}
            )

            raise HTTPException(
                status_code=500,
                detail="Falha ao inicializar banco de dados PostgreSQL"
            )

    except Exception as e:
        logger.error(f"Erro na inicialização do banco: {e}")
        raise HTTPException(status_code=500, detail=str(e))