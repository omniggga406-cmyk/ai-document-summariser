# Deployment Guide

## Prerequisites

- Docker & Docker Compose
- Kubernetes cluster (optional)
- Domain name
- SSL certificate
- API keys (OpenAI, etc.)

## Local Development

```bash
# Clone and setup
git clone <repo>
cd ai-document-summariser
cp .env.example .env

# Start services
docker-compose up -d

# Check services
docker-compose ps
```

## Production Deployment

### Option 1: Docker Compose (Single Server)

```bash
# Pull latest code
git pull origin main

# Update environment
cp .env.example .env.prod
# Edit with production values

# Start with production docker-compose
docker-compose -f docker-compose.prod.yml up -d

# Setup SSL with Nginx
# Configure reverse proxy
```

### Option 2: Kubernetes

```bash
# Create namespace
kubectl create namespace ai-summarizer

# Create secrets
kubectl create secret generic ai-summarizer-secrets \
  --from-env-file=.env.prod \
  -n ai-summarizer

# Deploy
kubectl apply -f k8s/deployment.yaml -n ai-summarizer
```

### Option 3: Cloud Platforms

#### AWS ECS
1. Create ECR repositories
2. Push images
3. Create ECS task definitions
4. Launch ECS services
5. Configure RDS for database
6. Setup CloudFront CDN

#### Google Cloud
1. Create GKE cluster
2. Push images to Container Registry
3. Deploy using kubectl
4. Setup Cloud SQL
5. Configure Cloud Load Balancing

#### Azure
1. Create AKS cluster
2. Push to Container Registry
3. Deploy using kubectl
4. Setup Azure Database
5. Configure Application Gateway

## SSL/TLS Configuration

### Using Let's Encrypt

```bash
# Install Certbot
sudo apt-get install certbot python3-certbot-nginx

# Get certificate
sudo certbot certonly --nginx -d your-domain.com

# Configure Nginx
# Copy cert paths to nginx config
```

## Monitoring

### Logging
```bash
# View logs
docker-compose logs backend

# Stream logs
docker-compose logs -f backend
```

### Performance
```bash
# Monitor containers
docker stats

# Database monitoring
# Access PgAdmin at http://localhost:5050
```

## Scaling

### Horizontal Scaling
- Add more backend replicas
- Use load balancer (nginx, HAProxy)
- Configure connection pooling

### Vertical Scaling
- Increase container resources
- Optimize database queries
- Enable caching

## Backup & Recovery

### Database Backup
```bash
# Backup
docker exec ai-summarizer-db pg_dump -U summarizer summarizer_db > backup.sql

# Restore
cat backup.sql | docker exec -i ai-summarizer-db psql -U summarizer summarizer_db
```

## Security

- Enable firewall
- Use VPN/Bastion host
- Rotate secrets regularly
- Enable audit logging
- Use HTTPS everywhere
