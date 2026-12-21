# Lab 3 - aluno-0488
FROM python:3.12-slim
LABEL aluno="0488"
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
# dependencias primeiro: camada em cache enquanto requirements.txt nao mudar
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
# usuario sem privilegios
RUN useradd --create-home --uid 10488 appuser
COPY --chown=appuser:appuser app.py .
USER appuser
EXPOSE 8080
CMD ["python", "app.py"]
