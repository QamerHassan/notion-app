#!/bin/sh

# wait-for-db.sh
# Usage: ./wait-for-db.sh <host> <cmd> [args...]

set -e

host="$1"
shift
cmd="$@"

echo "Waiting for PostgreSQL at $host:5432..."

# Wait until PostgreSQL is ready
until nc -z "$host" 5432; do
  echo "Postgres is unavailable - sleeping"
  sleep 2
done

echo "Postgres is up - executing command"
exec $cmd
