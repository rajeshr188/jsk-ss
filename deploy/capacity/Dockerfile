# Disposable capacity lab, never a production image. One cgroup covers all services.
ARG APP_IMAGE
FROM ${APP_IMAGE} AS application
FROM caddy:2.11.4-alpine@sha256:5f5c8640aae01df9654968d946d8f1a56c497f1dd5c5cda4cf95ab7c14d58648 AS proxy
FROM postgres:18.6-bookworm@sha256:f1ea2a1a4fb7b68d4836be1fdcb8a6466a89b072158bf9d97663600538c294c5
RUN apt-get update && apt-get install --no-install-recommends -y \
    pgbackrest openssl libbz2-1.0 libffi8 libgdbm6 liblzma5 libreadline8 libsqlite3-0 \
    && rm -rf /var/lib/apt/lists/*
COPY --from=application /usr/local /usr/local
RUN ldconfig && useradd --uid 10001 --create-home capacityapp
COPY --from=application /app /app
RUN mkdir -p /app/media && chown capacityapp:capacityapp /app/media
COPY --from=proxy /usr/bin/caddy /usr/local/bin/caddy
COPY schemes/tests /app/schemes/tests
COPY accounts/test*.py /app/accounts/
COPY deploy/capacity /lab
ENV PATH="/app/.venv/bin:/usr/lib/postgresql/18/bin:/usr/local/bin:/usr/bin:/bin" \
    PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
WORKDIR /app
ENTRYPOINT ["python", "/lab/run.py"]
