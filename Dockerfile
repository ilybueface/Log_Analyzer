FROM python:3.14
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY app .
RUN useradd --create-home appuser
USER appuser
CMD ["fastapi", "run", "manage.py", "--port", "8000"]