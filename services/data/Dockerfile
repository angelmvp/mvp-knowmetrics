# Contexto de construcción: raíz del repositorio (ver docker-compose.yml)
FROM python:3.12-slim
WORKDIR /app
COPY packages/sabermetrics_core /app/packages/sabermetrics_core
RUN pip install --no-cache-dir /app/packages/sabermetrics_core
COPY services/data/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt
COPY services/data /app/services/data
WORKDIR /app/services/data
EXPOSE 8001
CMD ["uvicorn", "data_svc.main:app", "--host", "0.0.0.0", "--port", "8001"]
