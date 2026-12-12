FROM python:3.14-slim
WORKDIR /app
RUN useradd --create-home appuser
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY ./app ./app
COPY ./alembic ./alembic
COPY ./alembic.ini ./alembic.ini
USER appuser
CMD ["fastapi", "run", "app/manage.py", "--port", "8000"]
