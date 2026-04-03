# Active-Data System

Sistema de Ingestão, Consolidação e Auditoria de Dados Financeiros

## Visão Geral

O Active-Data é um sistema projetado para coletar, processar e consolidar dados financeiros provenientes de relatórios exportados do sellerboard, garantindo organização cronológica, integridade e rastreabilidade completa.

## Funcionalidades

- **Ingestão Híbrida**: API automática ou upload manual de arquivos
- **Consolidação Incremental**: Nunca sobrescreve dados existentes
- **Auditoria Completa**: Logs detalhados de todas as operações
- **Saída Estruturada**: Planilha Excel pronta para Power BI
- **Agendamento**: Execução automática e manual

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
