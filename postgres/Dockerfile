FROM postgres:15

# Install locales for UTF-8 support
RUN apt-get update && apt-get install -y locales \
    && locale-gen en_US.UTF-8 \
    && update-locale LANG=en_US.UTF-8 \
    && rm -rf /var/lib/apt/lists/*

COPY 01-init.sql /docker-entrypoint-initdb.d/01-init.sql
COPY 02-insert-region-code.sql /docker-entrypoint-initdb.d/02-insert-region-code.sql


COPY pg_hba.conf /etc/postgresql/pg_hba.conf
