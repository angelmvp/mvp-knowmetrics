# Contexto de construcción: raíz del repositorio (ver docker-compose.yml)
FROM python:3.12-slim
WORKDIR /app
COPY packages/sabermetrics_core /app/packages/sabermetrics_core
RUN pip install --no-cache-dir /app/packages/sabermetrics_core
COPY services/agents/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt
COPY services/agents /app/services/agents
WORKDIR /app/services/agents
EXPOSE 8003
CMD ["uvicorn", "agents_svc.main:app", "--host", "0.0.0.0", "--port", "8003"]
