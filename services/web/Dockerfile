# Contexto de construcción: raíz del repositorio (ver docker-compose.yml)
FROM python:3.12-slim
WORKDIR /app
COPY services/web/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt
COPY services/web /app
EXPOSE 8501
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
