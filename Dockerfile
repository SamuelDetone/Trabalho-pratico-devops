# Usa uma imagem leve do Python
FROM python:3.9-slim

# Define a pasta de trabalho dentro do container
WORKDIR /app

# Copia os arquivos do seu PC para dentro do container
COPY . .

# Comando que será executado ao iniciar
CMD ["python", "app.py"]