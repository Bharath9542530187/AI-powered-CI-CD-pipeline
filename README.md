 # AI-powered CI/CD Pipeline

A to-do app with a pipeline that tests, reviews, scans and deploys every change.

## Problem it solves
AI-powered CI/CD pipeline that tests, reviews, scans and deploys a to-do application.
Manual testing and deployment are slow and error-prone. Risky changes can reach users unchecked, and error logs are hard to read. This project automates the checks and deployment, explains failures with AI and asks for approval on high-risk changes.

## Architecture
```mermaid
flowchart TD
    A[git push] --> B[Tests]
    B --> C[AI code review]
    C --> D[SonarQube scan]
    D --> E[Docker build and Trivy scan]
    E --> F[Risk score]
    F -->|low| H[Publish image and update k8s.yaml]
    F -->|high| G[Manual approval]
    G --> H
    H --> I[Argo CD deploys to Kubernetes]
```

## Tools
| Tool | Purpose |
|---|---|
| Python, Flask | To-do app |
| SQLite | Stores tasks |
| Gunicorn | Application server |
| Pytest | Tests |
| Git, GitHub | Source code |
| GitHub Actions | Runs the pipeline |
| Groq (gpt-oss-20b) | Code review and failure explanation |
| SonarQube Cloud | Code analysis |
| Docker | Container image |
| Trivy | Image vulnerability scan |
| GitHub Container Registry | Stores the image |
| Kubernetes (Docker Desktop) | Runs the app |
| Argo CD | Deploys from Git |

## Files
| File | Purpose |
|---|---|
| app.py | To-do app: add and complete tasks, with CSRF protection |
| test_app.py | Tests the home page and adding a task |
| requirements.txt | Python packages |
| Dockerfile | Builds the image and runs it as a non-root user |
| .github/workflows/ci.yml | The pipeline |
| review.py | AI review of the latest commit |
| risk.py | Risk score |
| explain.py | AI explanation of build failures |
| sonar-project.properties | SonarQube settings |
| k8s.yaml | Deployment, Service and storage |
| argocd-app.yaml | Connects Argo CD to this repository |

## Risk score
| Changed file | Points |
|---|---|
| .github/ | 4 |
| Dockerfile | 3 |
| k8s.yaml | 3 |
| requirements.txt | 2 |
| app.py | 2 |
| test_app.py | 2 |

A total of 4 or more is high risk and needs manual approval.

## Setup from zero

### 1. Install
- Git
- Docker Desktop, with Kubernetes enabled in Settings (Kubeadm)

### 2. Get the code
Fork this repository, then clone your fork:

    git clone https://github.com/YOUR-USERNAME/AI-powered-CI-CD-pipeline.git
    cd AI-powered-CI-CD-pipeline

Enable workflows in the Actions tab of your fork.

### 3. Use your own names
- `.github/workflows/ci.yml`: change the owner in `IMAGE` (lowercase)
- `argocd-app.yaml`: change `repoURL`
- `sonar-project.properties`: change the organization and project key

### 4. Accounts and secrets
- Create a Groq API key at console.groq.com
- Import the repository into SonarQube Cloud (Free plan), turn off Automatic Analysis and create a token
- In GitHub, go to Settings, Secrets and variables, Actions, and add `GROQ_API_KEY` and `SONAR_TOKEN`

Never put keys in the code.

### 5. Approval gate
In Settings, Environments, create `production` and add yourself as a required reviewer.

### 6. First pipeline run
Commit and push your changes. Approve the run if it is waiting. After it passes, set the `ai-cicd` package visibility to Public.

    git add .
    git commit -m "my setup"
    git push

### 7. Install Argo CD

    git pull
    kubectl create namespace argocd
    kubectl apply -n argocd --server-side --force-conflicts -f https://raw.githubusercontent.com/argoproj/argo-cd/stable/manifests/install.yaml
    kubectl wait --for=condition=Available deployment --all -n argocd --timeout=300s
    kubectl apply -f argocd-app.yaml

### 8. Open the app

    kubectl port-forward service/ai-cicd 8080:5000

Visit http://localhost:8080

### 9. Open Argo CD

    kubectl port-forward svc/argocd-server -n argocd 8443:443

Visit https://localhost:8443 and log in as `admin`. The first password is stored in the `argocd-initial-admin-secret` secret, base64 encoded (PowerShell):

    $p = kubectl -n argocd get secret argocd-initial-admin-secret -o jsonpath="{.data.password}"
    [Text.Encoding]::UTF8.GetString([Convert]::FromBase64String($p))

Change it after logging in.

## Daily use
Run `git pull` before editing locally, because the pipeline also commits to the repository. Then commit and push. Argo CD deploys within a few minutes.

## Troubleshooting
| Problem | Fix |
|---|---|
| Workflow fails in 0 seconds | Check YAML spacing |
| Pod in CrashLoopBackOff | Run `kubectl logs` and check requirements.txt |
| SonarQube step fails | Check the token and turn off Automatic Analysis |
| Page stops loading | Run port-forward again |
| Run is waiting | Approve it under Review deployments |

## Limitations
- Runs on a local cluster, so the app is not public
- One pod only, because of SQLite
- The risk score looks only at file names
- The SonarQube quality gate does not block the pipeline
- The image is rebuilt before publishing, so it is not the exact one Trivy scanned
- AI feedback can be wrong



What makes this project different?
A normal CI/CD project only automates deployment.

Our project will additionally:
1. Analyze failed CI/CD jobs using AI.
2. Explain Docker build failures.
3. Analyze Kubernetes deployment errors.
4. Detect vulnerabilities before deployment.
5. Assess deployment risks.
6. Recommend rollback when deployment health deteriorates.
7. Generate incident reports.
