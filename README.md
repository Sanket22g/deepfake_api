# Deepfake Detection API

FastAPI-based deepfake detection service using EfficientNet-B0.

## Features
- REST API for deepfake detection
- Returns prediction with confidence scores
- Dockerized for easy deployment
- CORS enabled for web applications

## Quick Start

### Using Docker Hub
```bash
docker pull YOUR_DOCKERHUB_USERNAME/deepfake-api:latest
docker run -p 8000:8000 YOUR_DOCKERHUB_USERNAME/deepfake-api:latest
```

### Build Locally
```bash
docker build -t deepfake-api .
docker run -p 8000:8000 deepfake-api
```

### Using Docker Compose
```bash
docker-compose up
```

## API Usage

**Endpoint:** `POST http://localhost:8000/predict`

**Example with cURL:**
```bash
curl -X POST -F "file=@image.jpg" http://localhost:8000/predict
```

**Response:**
```json
{
  "prediction": 0,
  "confidence": 0.87,
  "probabilities": {
    "class_0": 0.87,
    "class_1": 0.13
  }
}
```

## Development

```bash
pip install -r requirements.txt
uvicorn app:app --reload
```

## License
MIT
