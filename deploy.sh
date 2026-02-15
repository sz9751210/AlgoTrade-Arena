#!/bin/bash

# Deploy AlgoTrade Arena
# Interactive setup script

echo "=========================================="
echo "   AlgoTrade Arena - Deployment Setup"
echo "=========================================="

# Check for Docker
if ! command -v docker &> /dev/null; then
    echo "Error: Docker is not installed. Please install Docker first."
    exit 1
fi

# Check for Docker Compose
if ! command -v docker-compose &> /dev/null; then
    # Start looking for 'docker compose' plugin if 'docker-compose' returns fail
    if ! docker compose version &> /dev/null; then
        echo "Error: Docker Compose is not installed."
        exit 1
    fi
     # define command alias for this script execution
    DOCKER_COMPOSE_CMD="docker compose"
else
    DOCKER_COMPOSE_CMD="docker-compose"
fi

echo "Detected Compose command: $DOCKER_COMPOSE_CMD"

# Prompt for Configuration
echo ""
echo "Please configure your environment:"

read -p "Enter Database Password [default: secure_password]: " DB_PASSWORD
DB_PASSWORD=${DB_PASSWORD:-secure_password}

read -p "Enter Database Name [default: algotrade_arena]: " DB_NAME
DB_NAME=${DB_NAME:-algotrade_arena}

read -p "Enter Backend Port [default: 8001]: " BACKEND_PORT
BACKEND_PORT=${BACKEND_PORT:-8001}

read -p "Enter Frontend Port [default: 3000]: " FRONTEND_PORT
FRONTEND_PORT=${FRONTEND_PORT:-3000}

# Create .env file
echo "Creating .env file..."
cat > .env <<EOF
POSTGRES_USER=user
POSTGRES_PASSWORD=$DB_PASSWORD
POSTGRES_DB=$DB_NAME
BACKEND_PORT=$BACKEND_PORT
FRONTEND_PORT=$FRONTEND_PORT
EOF

echo ".env file created."

# Build and Run
echo ""
echo "Building and starting services..."
$DOCKER_COMPOSE_CMD up -d --build

# Check status
if [ $? -eq 0 ]; then
    echo ""
    echo "=========================================="
    echo "   Deployment Successful!"
    echo "=========================================="
    echo "Frontend: http://localhost:$FRONTEND_PORT"
    echo "Backend:  http://localhost:$BACKEND_PORT"
    echo "Database: localhost:5432 (default)"
    echo ""
    echo "To stop: $DOCKER_COMPOSE_CMD down"
else
    echo "Deployment failed. Check logs with '$DOCKER_COMPOSE_CMD logs'."
fi
