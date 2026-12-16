# Build the static app with Node.
FROM node:26-slim AS builder

WORKDIR /app
# Dependencies first, in their own layer: reinstalled only when the lockfile changes.
COPY package.json package-lock.json ./
RUN --mount=type=cache,target=/root/.npm \
    npm ci
COPY . .
RUN npm run build


# Serve it with nginx, running as a non-root user (listens on 8080).
FROM nginxinc/nginx-unprivileged:stable-alpine

COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=builder /app/dist /usr/share/nginx/html
