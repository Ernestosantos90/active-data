# Constantes do sistema

# Status de importação
IMPORT_STATUS = {
    "PENDING": "pending",
    "PROCESSING": "processing",
    "COMPLETED": "completed",
    "FAILED": "failed",
}

# Tipos de fonte
SOURCE_TYPES = {"API": "api", "FILE": "file", "MANUAL": "manual"}

# Categorias de dados
DATA_CATEGORIES = {
    "AP": "accounts_payable",
    "AR": "accounts_receivable",
    "BANK": "bank_statements",
    "MARKETING": "marketing_expenses",
}

# Status de conflito
CONFLICT_STATUS = {
    "NONE": "none",
    "DUPLICATE": "duplicate",
    "INCONSISTENT": "inconsistent",
    "RESOLVED": "resolved",
}

# Colunas padrão da planilha
EXCEL_COLUMNS = [
    "period",
    "date",
    "company",
    "country",
    "currency",
    "category",
    "subcategory",
    "product",
    "revenue",
    "fees",
    "profit",
    "source_file",
    "import_date",
    "batch_id",
    "is_active",
    "version",
    "hash",
]

# Abas da planilha
EXCEL_SHEETS = {
    "BASE_CONSOLIDADA": "Base_Consolidada",
    "IMPORTACOES_LOG": "Importacoes_Log",
    "HISTORICO_LOTES": "Historico_Lotes",
    "CONFLITOS": "Conflitos",
}

# Configurações de hash
HASH_ALGORITHM = "sha256"
