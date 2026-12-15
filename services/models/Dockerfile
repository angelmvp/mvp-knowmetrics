# Contexto de construcción: raíz del repositorio (ver docker-compose.yml)
FROM python:3.12-slim
WORKDIR /app
COPY packages/sabermetrics_core /app/packages/sabermetrics_core
RUN pip install --no-cache-dir /app/packages/sabermetrics_core
COPY services/models/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt
COPY services/models /app/services/models
WORKDIR /app/services/models
EXPOSE 8002
CMD ["uvicorn", "models_svc.main:app", "--host", "0.0.0.0", "--port", "8002"]
