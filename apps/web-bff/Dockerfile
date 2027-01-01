# Build from the repository root: docker build -f apps/web-bff/Dockerfile .
FROM node:22-slim
WORKDIR /app
COPY apps/web-bff/package.json .
COPY apps/web-bff/src src
USER node
ENTRYPOINT ["node", "src/main.ts"]
