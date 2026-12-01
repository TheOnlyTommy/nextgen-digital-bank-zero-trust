FROM python:3.12-slim

WORKDIR /app

COPY application/requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY application ./application
COPY security ./security

RUN mkdir -p security/logs

EXPOSE 8000

CMD ["uvicorn", "application.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
