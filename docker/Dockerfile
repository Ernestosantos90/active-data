# Dockerfile para Active-Data
FROM python:3.11-slim

# Define diretório de trabalho
WORKDIR /app

# Instala dependências do sistema
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copia requirements e instala dependências Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia código da aplicação
COPY . .

# Cria diretórios necessários
RUN mkdir -p data/input data/fetched data/processed data/output data/backups data/temp data/logs spreadsheets

# Expõe porta
EXPOSE 8000

# Comando para executar
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]