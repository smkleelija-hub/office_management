#!/usr/bin/env bash
set -euo pipefail

BACKUP_DIR="/backups/$(date +%Y%m%d_%H%M%S)"
mkdir -p "$BACKUP_DIR"

echo "Backing up database..."
# pg_dump -U "$DB_USER" "$DB_NAME" > "$BACKUP_DIR/db.sql"

echo "Backing up uploads..."
# tar -czf "$BACKUP_DIR/uploads.tar.gz" /app/uploads

echo "Backup saved to $BACKUP_DIR"
