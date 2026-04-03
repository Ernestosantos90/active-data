API backend para ingestão, sincronização e processamento de dados com foco em automação e integração com serviços externos.

📌 Visão Geral

O Active-Data é uma API desenvolvida para:

📥 Importar dados de diferentes fontes
🔄 Sincronizar informações automaticamente
⚙️ Processar dados de forma estruturada
🧠 Preparar base para análise e BI
🛠️ Executar operações manuais sob demanda

Arquitetura modular pensada para escala, manutenção e evolução com IA.

🛠️ Tecnologias Utilizadas
Python
FastAPI
Uvicorn
Pydantic
Logging estruturado
📂 Estrutura do Projeto
active-data/
│
├── app/
│   ├── main.py
│   ├── core/
│   │   ├── config.py
│   │   ├── logger.py
│   │   ├── security.py
│   │   └── constants.py
│   │
│   ├── api/
│   │   ├── routes/
│   │   │   ├── webhook.py
│   │   │   ├── sync.py
│   │   │   ├── health.py
│   │   │   └── manual.py
│   │   └── dependencies.py
│   │
│   ├── services/
│   │   ├── clickup_service.py
│   │   ├── sync_service.py
│   │   ├── versioning_service.py
│   │   ├── excel_service.py
│   │   ├── docling_service.py
│   │
│   ├── models/
│   ├── schemas/
│   └── utils/
│
├── requirements.txt
├── .env
└── README.md
⚙️ Como Rodar o Projeto
1️⃣ Criar ambiente virtual
python -m venv venv
2️⃣ Ativar ambiente

Windows (PowerShell):

venv\Scripts\Activate

Linux/Mac:

source venv/bin/activate
3️⃣ Instalar dependências
pip install -r requirements.txt
4️⃣ Rodar a aplicação
uvicorn app.main:app --reload
🌐 Endpoints
Método	Endpoint	Descrição
GET	/health	Verificação de saúde da API
POST	/import	Importar dados
POST	/fetch	Buscar dados
POST	/refresh	Atualizar dados
POST	/manual	Operações manuais
📊 Documentação (Swagger)

A documentação interativa está disponível em:

👉 http://localhost:8000/docs

🧠 Arquitetura

Fluxo padrão da aplicação:

Request → Routes → Services → Utils → Response
🔹 Camadas
Routes: Recebem requisições HTTP
Services: Contêm regras de negócio
Utils: Funções auxiliares
Core: Configurações e segurança
🔒 Segurança
Uso de variáveis de ambiente (.env)
Estrutura preparada para autenticação futura (JWT)
Separação de responsabilidades
📈 Roadmap
 Autenticação JWT
 Integração com banco de dados
 Dashboard de monitoramento
 Pipeline de dados automatizado
 Integração com IA para análise
👨‍💻 Autor

Ernesto Santos
📍 São Paulo, Brasil
💡 Foco em Backend • Dados • Automação

⭐ Contribuição

Contribuições são bem-vindas!

Fork o projeto
Crie uma branch (feature/minha-feature)
Commit suas alterações
Push para a branch
Abra um Pull Request

