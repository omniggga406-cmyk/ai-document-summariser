# AI Document Summarizer 🤖📄

A production-ready, full-stack AI-powered document summarization platform with support for PDF, DOCX, PPTX, and TXT files. Features specialized modes for legal documents with plain language explanations, medical, financial, and technical documents.

## ✨ Key Features

### 📄 Document Support
- ✅ PDF (with text extraction and metadata)
- ✅ DOCX (Microsoft Word documents)
- ✅ PPTX (PowerPoint presentations)
- ✅ TXT (Plain text files)
- ✅ Support for up to 50MB files

### 🧠 AI Capabilities
- **General Summary**: Quick, balanced summaries
- **Legal Mode**: Plain language explanations, clause analysis, risk identification
- **Medical Mode**: Healthcare document analysis
- **Financial Mode**: Financial document analysis
- **Technical Mode**: Technical documentation summarization

### 🎨 User Interface
- Modern, responsive React/Next.js frontend
- Drag-and-drop file upload
- Real-time processing indicators
- Document comparison
- Export options (PDF, DOCX, JSON)
- Customizable summary length (short, medium, long)
- Tone selection (formal, casual, technical, professional)

### ⚙️ Backend Features
- FastAPI with async/await support
- PostgreSQL database with optimized schema
- Redis caching (24-hour TTL)
- JWT authentication
- Rate limiting (100 req/min, 1000/hour)
- Comprehensive error handling
- Structured logging
- OpenAI GPT-4 integration

### 🐳 Infrastructure
- Docker & Docker Compose
- Multi-container orchestration
- Health checks on all services
- PgAdmin for database management
- Volume persistence

## 🚀 Quick Start

### Prerequisites
- Docker & Docker Compose (v1.29+)
- OpenAI API Key
- 4GB RAM minimum

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/omniggga406-cmyk/ai-document-summariser.git
cd ai-document-summariser
```

2. **Configure environment**
```bash
cp .env.example .env
# Edit .env and add your OpenAI API key
```

3. **Start all services**
```bash
docker-compose up -d
```

4. **Access the application**
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs
- Database Admin: http://localhost:5050

## 📚 Documentation

- [API Documentation](./docs/API.md) - Complete API reference
- [Deployment Guide](./docs/DEPLOYMENT.md) - Production deployment
- [Architecture Overview](./docs/ARCHITECTURE.md) - System design
- [Legal Mode Guide](./docs/LEGAL_MODE.md) - Legal features
- [Troubleshooting](./docs/TROUBLESHOOTING.md) - Common issues

## 🏗️ Project Structure

```
ai-document-summariser/
├── backend/                 # FastAPI backend
│   ├── app/
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── routes/
│   │   ├── services/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── database/
│   │   ├── middleware/
│   │   ├── utils/
│   │   └── tests/
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/                # Next.js React app
│   ├── src/
│   │   ├── components/
│   │   ├── hooks/
│   │   ├── pages/
│   │   ├── utils/
│   │   ├── styles/
│   │   └── types/
│   ├── package.json
│   └── Dockerfile
├── database/
│   └── schema.sql          # PostgreSQL schema
├── docs/                   # Documentation
├── docker-compose.yml
└── .env.example
```

## 🔌 API Endpoints

### Documents
```
POST   /api/documents/upload    - Upload files
GET    /api/documents/{id}      - Get document
GET    /api/documents           - List documents
DELETE /api/documents/{id}      - Delete document
```

### Summarization
```
POST   /api/summarize          - Generate summary
GET    /api/summaries/{id}     - Get summary
POST   /api/summaries/compare  - Compare documents
```

### Legal Analysis
```
POST   /api/legal/analyze      - Analyze legal document
GET    /api/legal/{id}         - Get legal analysis
POST   /api/legal/extract      - Extract clauses
```

### Health
```
GET    /health                 - Health check
GET    /docs                   - API documentation
```

## 🔐 Security Features

- JWT authentication on all protected routes
- Rate limiting (configurable)
- File size validation (50MB max)
- Format validation
- Input sanitization
- CORS protection
- Secure password hashing
- Environment variable protection

## 🧪 Testing

```bash
# Run backend tests
cd backend
pytest

# Run with coverage
pytest --cov=app tests/
```

## 📊 Performance

- Document parsing: <2s (typical)
- Summarization: <5s (depends on AI response)
- Caching: 24-hour TTL
- Async processing
- Database connection pooling
- Redis optimization

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Change ports in docker-compose.yml or kill existing process
lsof -ti:3000 | xargs kill -9  # Frontend
lsof -ti:8000 | xargs kill -9  # Backend
```

### Database Connection Issues
```bash
# Check database logs
docker-compose logs db

# Verify connection
docker-compose exec db pg_isready
```

### API Not Responding
```bash
# Check backend logs
docker-compose logs backend

# Verify health
curl http://localhost:8000/health
```

See [TROUBLESHOOTING.md](./docs/TROUBLESHOOTING.md) for more solutions.

## 📝 Configuration

Edit `.env` to customize:

```bash
# Database
DB_USER=summarizer
DB_PASSWORD=securepass123
DB_NAME=summarizer_db

# AI
OPENAI_API_KEY=sk-...
AI_MODEL=gpt-4-turbo

# Security
JWT_SECRET=your-secret-key

# File Upload
MAX_FILE_SIZE=52428800  # 50MB

# Rate Limiting
RATE_LIMIT_REQUESTS=100
RATE_LIMIT_PERIOD=60
```

## 🚢 Deployment

See [DEPLOYMENT.md](./docs/DEPLOYMENT.md) for production deployment:

- AWS (ECS, RDS, CloudFront)
- Google Cloud (App Engine, Cloud SQL)
- Azure (App Service, SQL Database)
- DigitalOcean (App Platform)

## 📈 Monitoring

The application includes:
- Structured JSON logging
- Health check endpoints
- Database query logging
- Error tracking
- Performance metrics

## 🤝 Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](./CONTRIBUTING.md)

## 📄 License

This project is licensed under the MIT License - see [LICENSE](./LICENSE) file

## 💬 Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Check [TROUBLESHOOTING.md](./docs/TROUBLESHOOTING.md)
- Review [API documentation](./docs/API.md)

## 🎯 Roadmap

- [ ] Support for more file formats (XLSX, PPT)
- [ ] OCR for scanned documents
- [ ] Multi-language support
- [ ] Advanced document comparison
- [ ] Batch processing
- [ ] Custom models
- [ ] Advanced analytics

---

**Built with ❤️ for document analysis**
