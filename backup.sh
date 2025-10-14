#!/bin/bash

# Backup script for n8n data
# Assumes docker-compose is running

BACKUP_DIR="./backups/$(date +%Y%m%d_%H%M%S)"
mkdir -p "$BACKUP_DIR"

echo "Starting backup to $BACKUP_DIR"

# Dump PostgreSQL database
export PGPASSWORD=karrot123
docker-compose exec postgres pg_dump -U karrot -d karrot_app > "$BACKUP_DIR/n8n_db.sql"

# Export n8n workflows
docker-compose exec n8n n8n export:workflow --all --output=/tmp/workflows.json
docker cp $(docker-compose ps -q n8n):/tmp/workflows.json "$BACKUP_DIR/"

# Export n8n credentials
docker-compose exec n8n n8n export:credentials --all --output=/tmp/credentials.json
docker cp $(docker-compose ps -q n8n):/tmp/credentials.json "$BACKUP_DIR/"

# Backup n8n data volume
docker run --rm -v n8n_data:/data -v "$(pwd)/$BACKUP_DIR:/backup" alpine tar czf /backup/n8n_data.tar.gz -C /data .

# Backup PostgreSQL data directory (bind mount)
cp -r ./postgres/data "$BACKUP_DIR/postgres_data"

echo "Backup completed successfully in $BACKUP_DIR"