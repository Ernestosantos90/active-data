#!/usr/bin/env python3
"""
Script de teste para conexão PostgreSQL
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.services.database_service import DatabaseService
from app.core.config import settings

def test_postgres_connection():
    """Testa conexão com PostgreSQL"""
    print("🔍 Testando conexão com PostgreSQL...")

    # Usar URL do settings
    connection_string = settings.postgres_url
    print(f"📍 Conectando em: {connection_string}")

    db_service = DatabaseService(connection_string)

    if db_service.connect():
        print("✅ Conexão estabelecida com sucesso!")

        # Testar query simples
        result = db_service.execute_query("SELECT version()")
        if result:
            print(f"📊 Versão do PostgreSQL: {result[0]['version']}")

        # Testar tabelas
        tables = db_service.execute_query("""
            SELECT table_name
            FROM information_schema.tables
            WHERE table_schema = 'public'
            ORDER BY table_name
        """)

        if tables:
            print("📋 Tabelas encontradas:")
            for table in tables:
                print(f"  - {table['table_name']}")

        db_service.disconnect()
        print("🔌 Conexão fechada")
        return True
    else:
        print("❌ Falha na conexão")
        return False

if __name__ == "__main__":
    success = test_postgres_connection()
    sys.exit(0 if success else 1)