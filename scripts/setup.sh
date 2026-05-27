#!/bin/bash
set -e

echo "Starting setup..."

if [ ! -f .env ]; then
    echo "Creating .env from .env.example..."
    cp .env.example .env
fi

echo "Building images and starting services in detached mode..."
docker compose up --build -d

echo "Waiting for database to be ready..."
sleep 5

echo "Applying migrations..."
docker compose exec backend alembic upgrade head

echo "Seeding initial data..."
docker compose exec backend python scripts/seed.py

echo "Setup completed successfully!"
echo "Access the application at http://localhost"
