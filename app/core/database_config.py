from sqlalchemy.orm import declarative_base

# Base global para os modelos ORM
Base = declarative_base()
# Função padrão para FastAPI: retorna a instância do serviço de banco de dados
def get_db():
    db = db_config.get_database_service()
    if db is None:
        raise Exception("Database not initialized")
    return db
from typing import Optional
from ..services.database_service import DatabaseService

class DatabaseConfig:
    """Configuração de conexão com banco de dados"""

    def __init__(self):
        self.db_service: Optional[DatabaseService] = None

    def initialize_database(self, connection_string: str) -> bool:
        """Inicializa conexão com banco de dados"""
        self.db_service = DatabaseService(connection_string)
        return self.db_service.connect()

    def get_database_service(self) -> Optional[DatabaseService]:
        """Retorna instância do serviço de banco de dados"""
        return self.db_service

    def close_connection(self):
        """Fecha conexão com banco de dados"""
        if self.db_service:
            self.db_service.disconnect()
            self.db_service = None

# Instância global
db_config = DatabaseConfig()