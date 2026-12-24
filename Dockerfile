FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --only-binary :all: -r requirements.txt
COPY app.py .
RUN useradd --create-home --uid 1000 appuser && mkdir /data && chown appuser /data
ENV DB_PATH=/data/todo.db
USER appuser
EXPOSE 5000
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
