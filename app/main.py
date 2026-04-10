from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .core.config import settings
# from .core.logger import log  # Temporariamente comentado
from .api.routes import health, import_data, fetch_data, refresh, manual, test_connections, auth, audit, stats
from .services.excel_service import ExcelService

# Cria aplicação FastAPI
app = FastAPI(
    title="Active-Data API",
    description="Sistema de Ingestão, Consolidação e Auditoria de Dados Financeiros",
    version=settings.app_version,
    debug=settings.debug,
)

# Configura CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Em produção, especificar origens permitidas
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Inclui rotas
app.include_router(auth.router, prefix="/api/v1/auth", tags=["Authentication"])
app.include_router(stats.router, prefix="/api/v1", tags=["Statistics"])
app.include_router(audit.router, prefix="/api/v1", tags=["Audit"])
app.include_router(health.router, prefix="/api/v1", tags=["Health"])
app.include_router(import_data.router, prefix="/api/v1", tags=["Import"])
app.include_router(fetch_data.router, prefix="/api/v1", tags=["Fetch"])
app.include_router(refresh.router, prefix="/api/v1", tags=["Refresh"])
app.include_router(manual.router, prefix="/api/v1", tags=["Manual"])
app.include_router(test_connections.router, prefix="/api/v1", tags=["Test Connections"])


# Evento de startup
@app.on_event("startup")
async def startup_event():
    """Inicializa recursos na startup"""
    log.info("Iniciando Active-Data API")

    # Cria workbook principal se não existir
    excel_service = ExcelService()
    excel_service.create_main_workbook()

    # Inicia agendador (se configurado)
    # scheduler.add_job(lambda: log.info("Scheduled task"), 60)
    # scheduler.start()

    log.info("Active-Data API iniciado com sucesso")


# Evento de shutdown
@app.on_event("shutdown")
async def shutdown_event():
    """Limpa recursos no shutdown"""
    log.info("Encerrando Active-Data API")
    # scheduler.stop()


# Rota raiz
@app.get("/")
async def root():
    """Rota raiz"""
    return {
        "message": "Active-Data API",
        "version": settings.app_version,
        "status": "running",
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000, reload=settings.debug)
