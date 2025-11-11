# Umair Gul Kubernetes App

A simple Flask web app deployed using Kubernetes.

## Features
- Flask app (`app.py`)
- Docker containerization
- Kubernetes deployment and service manifests
- GitHub Actions CI/CD pipeline

## Run locally
```bash
pip install -r requirements.txt
python app.py
```

## Build Docker image
```bash
docker build -t gulumair/kubernetes-app:latest .
docker run -p 5000:5000 gulumair/kubernetes-app:latest
```

## Deploy to Kubernetes
```bash
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
```

## GitHub Actions CI/CD
The included workflow (`.github/workflows/docker-ci.yml`) builds the image and pushes to Docker Hub if configured.

To enable pushing:
1. Go to your GitHub repo → Settings → Secrets and variables → Actions.
2. Add:
   - `DOCKERHUB_USERNAME` = `gulumair`
   - `DOCKERHUB_TOKEN` = (your Docker Hub personal access token)
