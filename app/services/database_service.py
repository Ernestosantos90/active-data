from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, declarative_base
from typing import Optional, Dict, Any, List
import logging

logger = logging.getLogger(__name__)

Base = declarative_base()

class DatabaseService:
    """Serviço de conexão com PostgreSQL"""

    def __init__(self, connection_string: str):
        self.connection_string = connection_string
        self.engine = None
        self.SessionLocal = None

    def connect(self) -> bool:
        """Testa conexão com o banco de dados"""
        try:
            self.engine = create_engine(self.connection_string)
            self.SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)

            # Testa conexão
            with self.engine.connect() as conn:
                conn.execute(text("SELECT 1"))
                logger.info("Conexão com PostgreSQL estabelecida com sucesso")
                return True
        except Exception as e:
            logger.error(f"Erro ao conectar com PostgreSQL: {e}")
            return False

    def disconnect(self):
        """Fecha conexão"""
        if self.engine:
            self.engine.dispose()
            logger.info("Conexão com PostgreSQL fechada")

    def execute_query(self, query: str, params: Optional[Dict[str, Any]] = None) -> Optional[list]:
        """Executa query SELECT e retorna resultados"""
        if not self.engine:
            return None

        try:
            with self.engine.connect() as conn:
                result = conn.execute(text(query), params or {})
                return [dict(row) for row in result]
        except Exception as e:
            logger.error(f"Erro ao executar query: {e}")
            return None

    def save_financial_data(self, data: List[Dict[str, Any]]) -> bool:
        """Salva dados financeiros no banco"""
        if not self.engine:
            return False

        try:
            with self.engine.connect() as conn:
                for record in data:
                    conn.execute(text("""
                        INSERT INTO financial_data
                        (transaction_id, date, category, period, amount, description, source)
                        VALUES (:transaction_id, :date, :category, :period, :amount, :description, :source)
                        ON CONFLICT (transaction_id) DO NOTHING
                    """), record)
                conn.commit()
                logger.info(f"Salvos {len(data)} registros financeiros")
                return True
        except Exception as e:
            logger.error(f"Erro ao salvar dados financeiros: {e}")
            return False

    def get_financial_data(self, filters: Optional[Dict[str, Any]] = None) -> Optional[List[Dict[str, Any]]]:
        """Busca dados financeiros com filtros"""
        if not self.engine:
            return None

        try:
            query = "SELECT * FROM financial_data WHERE 1=1"
            params = {}

            if filters:
                if 'start_date' in filters:
                    query += " AND date >= :start_date"
                    params['start_date'] = filters['start_date']
                if 'end_date' in filters:
                    query += " AND date <= :end_date"
                    params['end_date'] = filters['end_date']
                if 'category' in filters:
                    query += " AND category = :category"
                    params['category'] = filters['category']
                if 'period' in filters:
                    query += " AND period = :period"
                    params['period'] = filters['period']

            query += " ORDER BY date DESC"

            with self.engine.connect() as conn:
                result = conn.execute(text(query), params)
                return [dict(row) for row in result]
        except Exception as e:
            logger.error(f"Erro ao buscar dados financeiros: {e}")
            return None

    def log_audit(self, operation: str, details: Optional[Dict[str, Any]] = None,
                  level: str = "INFO", batch_id: Optional[str] = None) -> bool:
        """Registra operação de auditoria"""
        return self.execute_command("""
            INSERT INTO audit_log (operation, details, level, batch_id)
            VALUES (:operation, :details, :level, :batch_id)
        """, {
            'operation': operation,
            'details': details,
            'level': level,
            'batch_id': batch_id
        })

    def create_batch(self, batch_id: str) -> bool:
        """Cria novo batch"""
        return self.execute_command("""
            INSERT INTO batches (batch_id, status)
            VALUES (:batch_id, 'processing')
        """, {'batch_id': batch_id})

    def update_batch_status(self, batch_id: str, status: str,
                           total_records: int = 0, errors: Optional[str] = None) -> bool:
        """Atualiza status do batch"""
        params = {
            'batch_id': batch_id,
            'status': status,
            'total_records': total_records,
            'errors': errors
        }

        if status == 'completed':
            params['completed_at'] = 'CURRENT_TIMESTAMP'

        return self.execute_command("""
            UPDATE batches
            SET status = :status,
                total_records = :total_records,
                errors = :errors,
                completed_at = CASE WHEN :status = 'completed' THEN CURRENT_TIMESTAMP ELSE completed_at END
            WHERE batch_id = :batch_id
        """, params)