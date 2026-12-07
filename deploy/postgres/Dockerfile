ARG POSTGRES_BASE=postgres:18.6-bookworm@sha256:f1ea2a1a4fb7b68d4836be1fdcb8a6466a89b072158bf9d97663600538c294c5
FROM ${POSTGRES_BASE}
# Build and scan this image off-host; use its immutable digest in Compose.
RUN apt-get update && apt-get install --no-install-recommends -y ca-certificates pgbackrest \
    && rm -rf /var/lib/apt/lists/*
# Reviewed amd64 serving host. Upstream 1.20 fixes moby/sys/user parsing; verify
# the official artifact and fail the build on an incompatible architecture.
ADD --checksum=sha256:b1892636c281590f34bc63c1118f058cd9de66c4ea463772e3909672d8b302ac --chmod=0755 https://github.com/tianon/gosu/releases/download/1.20/gosu-amd64 /usr/local/bin/gosu
RUN gosu nobody true
COPY deploy/postgres/start.sh /usr/local/bin/jsk-postgres
COPY deploy/postgres/10-app-role.sh /docker-entrypoint-initdb.d/10-app-role.sh
RUN chmod 755 /usr/local/bin/jsk-postgres /docker-entrypoint-initdb.d/10-app-role.sh
ENTRYPOINT ["jsk-postgres"]
CMD ["postgres"]
