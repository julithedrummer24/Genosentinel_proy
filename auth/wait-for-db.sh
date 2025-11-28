#!/bin/sh
set -e

host="${DB_HOST:-mysql}"
port="${DB_PORT:-3306}"

>&2 echo "Esperando a que MySQL esté disponible en $host:$port..."

until nc -z "$host" "$port"; do
  >&2 echo "Esperando a que MySQL esté disponible en $host:$port..."
  sleep 2
done

>&2 echo "MySQL está disponible, iniciando Django..."
