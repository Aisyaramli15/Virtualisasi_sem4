FROM python:3.11-alpine
RUN addgroup -S appgroup && adduser -S appuser -G appgroup
WORKDIR /app
RUN pip install --no-cache-dir flask redis
COPY . .
RUN chown -R appuser:appgroup /app
USER appuser
CMD ["python", "app.py"]