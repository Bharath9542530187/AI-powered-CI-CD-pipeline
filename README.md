# AI-powered-CI-CD-pipeline
When I push code, GitHub Actions tests it, builds the Docker image and scans it with Trivy. If any step fails, an LLM reads the logs and explains the likely reason. If everything passes, I deploy the image to Kubernetes.
