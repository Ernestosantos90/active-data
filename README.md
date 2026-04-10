# Active-Data System

Sistema de Ingestão, Consolidação e Auditoria de Dados Financeiros com Autenticação

## Visão Geral

O Active-Data é um sistema projetado para coletar, processar e consolidar dados financeiros provenientes de relatórios exportados do sellerboard, garantindo organização cronológica, integridade e rastreabilidade completa.

## Funcionalidades

- **Autenticação JWT**: Sistema de login e registro de usuários
- **Ingestão Híbrida**: API automática ou upload manual de arquivos
- **Consolidação Incremental**: Nunca sobrescreve dados existentes
- **Auditoria Completa**: Logs detalhados de todas as operações
- **Saída Estruturada**: Planilha Excel pronta para Power BI
- **Agendamento**: Execução automática e manual
- **Teste de Conexões**: Validação de conexões com PostgreSQL, Google Sheets e Excel

## Instalação e Execução

### Backend

1. Instalar dependências:
```bash
pip install -r requirements.txt
```

2. Configurar banco PostgreSQL via Docker:
```bash
docker-compose up -d postgres
```

3. Executar migrações (init.sql será executado automaticamente)

4. Iniciar API:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend

1. Abrir `active-data-front-end/index.html` em um servidor HTTP (devido aos ES6 modules)

2. Ou usar extensão Live Server do VS Code

## Autenticação

### Criar Usuário

```bash
POST /api/v1/auth/register
{
  "username": "admin",
  "email": "admin@example.com",
  "password": "admin123",
  "full_name": "Administrator"
}
```

### Login

```bash
POST /api/v1/auth/login
{
  "username": "admin",
  "password": "admin123"
}
```

Retorna token JWT. Use `Authorization: Bearer <token>` nas requisições subsequentes.

### Usuário Inicial

- Username: `admin`
- Password: `admin123`

## API Endpoints

### Autenticação
- `POST /api/v1/auth/register` - Registrar usuário
- `POST /api/v1/auth/login` - Login
- `GET /api/v1/auth/verify` - Verificar token

### Dados
- `POST /api/v1/import` - Importar dados (requer auth)
- `GET /api/v1/audit` - Listar logs de auditoria (requer auth)

## Teste de Conexões

### PostgreSQL

```bash
# 1. Inicializar banco
POST /api/v1/init/database

# 2. Testar conexão
POST /api/v1/test/database
{
  "connection_string": "postgresql://active_user:active_pass@localhost:5432/active_data"
}
```

### Google Sheets

```bash
POST /api/v1/test/google-sheets
{
  "credentials_file": "path/to/service-account.json",
  "spreadsheet_id": "optional-spreadsheet-id"
}
```

### Excel

```bash
POST /api/v1/test/excel
{
  "file_path": "path/to/excel/file.xlsx"
}
```

## Configuração com Docker

Para usar PostgreSQL via Docker:

```bash
# Verificar se Docker está instalado
docker --version

# Se não estiver instalado, baixe em: https://www.docker.com/products/docker-desktop

# Iniciar serviços
docker compose up -d postgres

# Verificar se PostgreSQL está rodando
docker compose ps

# Acessar PostgreSQL
docker compose exec postgres psql -U active_user -d active_data

# Ver logs
docker compose logs postgres
```

## Configuração Manual

1. **Instalar PostgreSQL:**
   - Windows: Baixe em https://www.postgresql.org/download/windows/
   - Linux: `sudo apt install postgresql postgresql-contrib`
   - macOS: `brew install postgresql`

2. **Criar banco de dados:**

   ```sql
   -- Conectar como superusuário
   psql -U postgres

   -- Criar usuário e banco
   CREATE USER active_user WITH PASSWORD 'active_pass';
   CREATE DATABASE active_data OWNER active_user;
   GRANT ALL PRIVILEGES ON DATABASE active_data TO active_user;
   ```

3. **Executar script de inicialização:**

   ```bash
   psql -U active_user -d active_data -f docker/init.sql
   ```

4. **Configurar variáveis de ambiente:**
   - Copie `.env.example` para `.env`
   - Ajuste as variáveis `POSTGRES_*` se necessário

## Teste da Conexão

Execute o script de teste:

```bash
python test_postgres.py
```

Ou use a API:

```bash
# Inicializar
curl -X POST http://localhost:8000/api/v1/init/database

# Testar
curl -X POST http://localhost:8000/api/v1/test/database \
  -H "Content-Type: application/json" \
  -d '{"connection_string": "postgresql://active_user:active_pass@localhost:5432/active_data"}'
```

## Estrutura do Projeto

```
active-data/
├── app/
│   ├── main.py              # Ponto de entrada FastAPI
│   ├── core/                # Configurações centrais
│   ├── api/                 # Endpoints da API
│   ├── services/            # Lógica de negócio
│   ├── engines/             # Motores de processamento
│   ├── models/              # Modelos de dados
│   ├── schemas/             # Schemas Pydantic
│   ├── repositories/        # Acesso a dados
│   └── utils/               # Utilitários
├── data/                    # Dados do sistema
├── spreadsheets/            # Planilhas de saída
├── tests/                   # Testes
├── docker/                  # Containerização
└── requirements.txt         # Dependências
```

## Instalação

1. Clone o repositório
2. Crie ambiente virtual: `python -m venv venv`
3. Ative: `venv\Scripts\activate` (Windows)
4. Instale dependências: `pip install -r requirements.txt`
5. Configure variáveis em `.env`
6. Execute: `uvicorn app.main:app --reload`

## Uso

### API Endpoints

- `GET /health` - Verificação de saúde
- `POST /import` - Importar dados via arquivo
- `POST /fetch` - Buscar dados via API
- `POST /refresh` - Atualização manual
- `POST /manual` - Processamento manual

### Planilha de Saída

A planilha `active_data_main.xlsx` contém:

- **Base_Consolidada**: Dados principais consolidados
- **Importacoes_Log**: Controle de importações
- **Historico_Lotes**: Versões anteriores
- **Conflitos**: Dados inconsistentes

## Tecnologias

- **Python 3.9+**
- **FastAPI**: Framework web
- **Pandas**: Processamento de dados
- **OpenPyXL**: Manipulação Excel
- **Docling**: Processamento de documentos
- **Docker**: Containerização

## Desenvolvimento

Execute testes: `python -m pytest`

## Licença

Este projeto é propriedade da organização.
