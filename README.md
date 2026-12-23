# AI-powered CI/CD Pipeline

A small Flask app that I used to practise CI/CD.

## How it works
1. I push code to GitHub.
2. GitHub Actions runs the test, builds a Docker image and scans it with Trivy.
3. If a step fails, an AI model (Groq) explains the likely reason.
4. I deploy the app to Kubernetes on Docker Desktop using k8s.yaml.

## Run locally
    docker build -t ai-cicd:v1 .
    kubectl apply -f k8s.yaml
    kubectl port-forward service/ai-cicd 8080:5000

Then open http://localhost:8080
