# Build from the repository root: docker build -f domains/notification/services/notification-worker/Dockerfile .
FROM python:3.13-slim
WORKDIR /app
COPY domains/notification/services/notification-worker/src .
USER nobody
ENTRYPOINT ["python", "-m", "notification_worker"]
