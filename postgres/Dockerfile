FROM postgres:15

# Install locales for UTF-8 support
RUN apt-get update && apt-get install -y locales \
    && locale-gen en_US.UTF-8 \
    && update-locale LANG=en_US.UTF-8 \
    && rm -rf /var/lib/apt/lists/*

COPY init.sql /docker-entrypoint-initdb.d/init.sql
COPY pg_hba.conf /etc/postgresql/pg_hba.conf
