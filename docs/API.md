# API Documentation

## Authentication

All protected endpoints require a JWT token in the Authorization header:

```
Authorization: Bearer <jwt_token>
```

## Documents API

### Upload Documents

```http
POST /api/documents/upload
Content-Type: multipart/form-data

Parameters:
- files: List[File] (required) - Documents to upload
- mode: string (optional) - Analysis mode: general, legal, medical, financial, technical
```

**Response:**
```json
{
  "status": "success",
  "files_uploaded": 1,
  "documents": [
    {
      "id": "uuid",
      "filename": "document.pdf",
      "file_type": "pdf",
      "file_size": 1024000,
      "word_count": 5000
    }
  ]
}
```

### List Documents

```http
GET /api/documents

Query Parameters:
- page: int (optional, default: 1)
- per_page: int (optional, default: 20)
- sort: string (optional, default: created_at)
```

### Get Document

```http
GET /api/documents/{document_id}
```

### Delete Document

```http
DELETE /api/documents/{document_id}
```

## Summarization API

### Generate Summary

```http
POST /api/summarize
Content-Type: application/json

Body:
{
  "document_id": "uuid",
  "mode": "legal",
  "length": "medium",
  "tone": "professional"
}
```

**Modes:**
- `general` - Standard summary
- `legal` - Legal document with plain language
- `medical` - Medical document analysis
- `financial` - Financial document analysis
- `technical` - Technical documentation

**Lengths:**
- `short` - ~150 words
- `medium` - ~350 words
- `long` - ~600 words

**Tones:**
- `formal`
- `casual`
- `technical`
- `professional`

**Response:**
```json
{
  "id": "uuid",
  "document_id": "uuid",
  "summary": "Plain language explanation...",
  "mode": "legal",
  "length": "medium",
  "keywords": ["term1", "term2"],
  "tokens_used": 450,
  "created_at": "2024-01-15T10:00:00Z"
}
```

## Legal Analysis API

### Analyze Legal Document

```http
POST /api/legal/analyze
Content-Type: application/json

Body:
{
  "document_id": "uuid"
}
```

**Response:**
```json
{
  "id": "uuid",
  "summary_id": "uuid",
  "plain_language_summary": "This contract is...",
  "clauses": [
    {
      "title": "Payment Terms",
      "content": "Payment shall be made...",
      "importance": "high"
    }
  ],
  "risks": [
    {
      "risk": "Indefinite liability",
      "severity": "high",
      "recommendation": "Add liability cap"
    }
  ],
  "obligations": [
    {
      "party": "Buyer",
      "obligation": "Pay within 30 days"
    }
  ],
  "deadlines": [
    {
      "date": "2024-03-15",
      "description": "Payment due date"
    }
  ],
  "glossary": {
    "term": "definition"
  }
}
```

## Health Check

```http
GET /health
```

**Response:**
```json
{
  "status": "healthy",
  "version": "1.0.0"
}
```

## Error Responses

### 400 Bad Request
```json
{
  "detail": "Invalid request"
}
```

### 401 Unauthorized
```json
{
  "detail": "Invalid or missing authentication token"
}
```

### 404 Not Found
```json
{
  "detail": "Resource not found"
}
```

### 429 Too Many Requests
```json
{
  "detail": "Rate limit exceeded"
}
```

### 500 Internal Server Error
```json
{
  "detail": "Internal server error"
}
```
