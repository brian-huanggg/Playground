FROM python:3.12-alpine
WORKDIR /app
COPY --chmod=644 server.py .
USER 65532:65532
EXPOSE 8080
CMD ["python3", "-B", "server.py"]
