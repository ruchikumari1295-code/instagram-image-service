# Instagram Image Service

Scalable Instagram-like image management service using:

- AWS Lambda
- API Gateway
- S3
- DynamoDB
- LocalStack
- AWS SAM
- Docker

The service supports:

1. Upload image with metadata
2. List images with filters
3. View/download image
4. Delete image

---

# Architecture

```text
Client
   ↓
API Gateway
   ↓
Lambda Functions
   ↓
S3 (Image Storage)
   ↓
DynamoDB (Metadata Storage)
```

---

# Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.10 | Lambda runtime |
| AWS Lambda | Serverless compute |
| API Gateway | REST APIs |
| S3 | Image storage |
| DynamoDB | Metadata storage |
| LocalStack | Local AWS emulator |
| SAM CLI | Infrastructure as Code |
| Docker | Container runtime |
| Pytest | Unit testing |

---

# Project Structure

```text
instagram-image-service/
│
├── handlers/
│   ├── common/
│   │   ├── aws_clients.py
│   │   ├── constants.py
│   │   ├── response.py
│   │   └── validators.py
│   │
│   ├── upload/
│   │   └── handler.py
│   │
│   ├── list_images/
│   │   └── handler.py
│   │
│   ├── get_image/
│   │   └── handler.py
│   │
│   └── delete_image/
│       └── handler.py
│
├── layers/
│   └── python/
│       └── requirements.txt
│
├── swagger/
│   ├── index.html
│   └── openapi.yaml
│
├── tests/
│   ├── test_upload.py
│   ├── test_list.py
│   ├── test_get.py
│   └── test_delete.py
│
├── docker-compose.yml
├── Dockerfile
├── template.yaml
├── requirements.txt
├── pytest.ini
└── README.md
```

---

# Prerequisites

Install the following:

| Tool | Required |
|---|---|
| Python 3.10+ | Yes |
| Docker Desktop | Yes |
| AWS SAM CLI | Yes |
| Git | Yes |

---

# 1. Clone Repository

```bash
git clone <repo-url>
cd instagram-image-service
```

---

# 2. Create Virtual Environment

## Windows

```powershell
python -m venv venv
venv\Scripts\activate
```

## Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

# 3. Verify Docker

```bash
docker --version
docker ps
```

Docker Desktop must be running.

---

# 4. Verify SAM CLI

```bash
sam --version
```

Expected:

```text
SAM CLI, version x.x.x
```

---

# 5. Start LocalStack

```bash
docker-compose up -d
```

Verify:

```bash
docker ps
```

You should see:

```text
localstack/localstack
```

---

# 6. Build Project

IMPORTANT:

Dependencies are installed automatically inside Docker.

No manual `pip install` is required.

```bash
sam build --use-container
```

Expected:

```text
Build Succeeded
```

---

# 7. Start APIs Locally

```bash
sam local start-api
```

Expected:

```text
Mounting UploadFunction at http://127.0.0.1:3000/images [POST]
Mounting ListFunction at http://127.0.0.1:3000/images [GET]
Mounting GetFunction at http://127.0.0.1:3000/images/{id} [GET]
Mounting DeleteFunction at http://127.0.0.1:3000/images/{id} [DELETE]
```

---

# 8. Start Swagger UI

Open another terminal:

```bash
cd swagger
python -m http.server 8080
```

Open browser:

```text
http://localhost:8080
```

---

# API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /images | Upload image |
| GET | /images | List images |
| GET | /images/{id} | Get image |
| DELETE | /images/{id} | Delete image |

---

# Upload Image

## Endpoint

```http
POST /images
```

## Request Body

```json
{
  "image": "base64-image-data",
  "user_id": "user123",
  "tags": ["nature", "travel"]
}
```

## CURL

```bash
curl -X POST http://127.0.0.1:3000/images \
-H "Content-Type: application/json" \
-d "{\"image\":\"abc\",\"user_id\":\"u1\",\"tags\":[\"nature\"]}"
```

---

# List Images

## Endpoint

```http
GET /images
```

## Filters

### Filter by user_id

```http
GET /images?user_id=u1
```

### Filter by tag

```http
GET /images?tag=nature
```

---

# Get Image

## Endpoint

```http
GET /images/{id}
```

Example:

```http
GET /images/123
```

---

# Delete Image

## Endpoint

```http
DELETE /images/{id}
```

Example:

```http
DELETE /images/123
```

---

# Running Unit Tests

```bash
pytest
```

---

# Infrastructure as Code

All infrastructure is provisioned automatically using:

- AWS SAM
- CloudFormation

Resources created automatically:

- S3 bucket
- DynamoDB table
- Lambda functions
- API Gateway
- IAM roles

No manual AWS setup is required.

---

# Environment Variables

Configured in `template.yaml`.

| Variable | Purpose |
|---|---|
| AWS_ENDPOINT | LocalStack endpoint |
| S3_BUCKET_NAME | S3 bucket |
| DYNAMODB_TABLE_NAME | DynamoDB table |

---

# LocalStack

LocalStack is used to emulate AWS services locally.

Services used:

- S3
- DynamoDB
- Lambda
- API Gateway
- IAM
- CloudFormation

---

# Common Issues

## 1. sam not recognized

Install AWS SAM CLI and add to PATH.

Verify:

```bash
sam --version
```

---

## 2. Docker not running

Start Docker Desktop.

Verify:

```bash
docker ps
```

---

## 3. Internal Server Error

Check terminal logs running:

```bash
sam local start-api
```

Most common issues:

- wrong imports
- LocalStack connectivity
- missing __init__.py

---

# Production Deployment

Deploy to AWS:

```bash
sam deploy --guided
```

This automatically creates:

- API Gateway
- Lambda
- S3
- DynamoDB
- IAM roles

using `template.yaml`.

---

# Scalability Considerations

This design supports scalability because:

- Lambda auto-scales
- S3 is horizontally scalable
- DynamoDB supports on-demand scaling
- APIs are stateless

---

# Future Improvements

Possible production enhancements:

- Presigned S3 uploads
- Thumbnail generation
- Async processing with SQS
- CloudFront CDN
- JWT authentication
- Pagination
- Image compression
- Monitoring with CloudWatch
- CI/CD pipeline

---

# Author

Ruchi Kumari