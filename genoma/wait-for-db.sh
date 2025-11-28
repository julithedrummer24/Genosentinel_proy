#!/bin/sh
while ! nc -z mysql 3306; do
  echo "Esperando MySQL..."
  sleep 2
done
echo "MySQL está listo."
exec "$@"