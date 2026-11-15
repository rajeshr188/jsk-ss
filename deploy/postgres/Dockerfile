ARG POSTGRES_BASE=postgres:18.6-bookworm@sha256:f1ea2a1a4fb7b68d4836be1fdcb8a6466a89b072158bf9d97663600538c294c5
FROM ${POSTGRES_BASE}
# Build and scan this image off-host; use its immutable digest in Compose.
RUN apt-get update && apt-get install --no-install-recommends -y ca-certificates pgbackrest \
    && rm -rf /var/lib/apt/lists/*
COPY deploy/postgres/start.sh /usr/local/bin/jsk-postgres
COPY deploy/postgres/10-app-role.sh /docker-entrypoint-initdb.d/10-app-role.sh
RUN chmod 755 /usr/local/bin/jsk-postgres /docker-entrypoint-initdb.d/10-app-role.sh
ENTRYPOINT ["jsk-postgres"]
CMD ["postgres"]
