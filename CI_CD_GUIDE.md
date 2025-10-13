# CI/CD Guide for IntelliDoc RAG System

## Overview

This project uses GitHub Actions for continuous integration and deployment. The CI/CD pipeline includes automated testing, building, security scanning, and deployment workflows.

## Workflows

### 1. Backend Tests (`backend-tests.yml`)

**Triggers:**
- Push to `main` or `develop` branches
- Pull requests to `main` or `develop`
- Only when backend files change

**What it does:**
- Runs tests on Python 3.11 and 3.12
- Sets up PostgreSQL test database
- Installs dependencies
- Runs linting (flake8)
- Checks code formatting (black)
- Executes pytest with coverage
- Uploads coverage to Codecov
- Generates coverage reports

**Usage:**
```bash
# Runs automatically on push/PR
# View results in Actions tab
```

### 2. Frontend Tests (`frontend-tests.yml`)

**Triggers:**
- Push to `main` or `develop` branches
- Pull requests to `main` or `develop`
- Only when frontend files change

**What it does:**
- Runs tests on Node.js 18.x and 20.x
- Installs npm dependencies
- Runs ESLint (if configured)
- Type checks with TypeScript
- Executes Jest tests with coverage
- Builds production bundle
- Uploads artifacts

**Usage:**
```bash
# Runs automatically on push/PR
# Download build artifacts from Actions tab
```

### 3. Build Backend (`build-backend.yml`)

**Triggers:**
- Push to `main` branch
- Version tags (v*.*.*)
- Manual workflow dispatch

**What it does:**
- Builds Docker image for backend
- Tags with version and SHA
- Pushes to GitHub Container Registry
- Supports multi-platform (amd64, arm64)
- Uses build cache for speed
- Creates artifact attestation

**Image naming:**
```
ghcr.io/OWNER/REPO/backend:main
ghcr.io/OWNER/REPO/backend:v1.0.0
ghcr.io/OWNER/REPO/backend:sha-abc123
```

**Usage:**
```bash
# Pull and run the image
docker pull ghcr.io/OWNER/REPO/backend:latest
docker run -p 8000:8000 --env-file .env ghcr.io/OWNER/REPO/backend:latest
```

### 4. Build Frontend (`build-frontend.yml`)

**Triggers:**
- Push to `main` branch
- Version tags (v*.*.*)
- Manual workflow dispatch

**What it does:**
- Builds optimized production bundle
- Creates deployment archive
- Uploads artifacts
- (Optional) Builds Docker image on tags
- Pushes to Container Registry

**Usage:**
```bash
# Download and extract
tar -xzf frontend-build-*.tar.gz -C /var/www/html

# Or use Docker
docker pull ghcr.io/OWNER/REPO/frontend:latest
docker run -p 80:80 ghcr.io/OWNER/REPO/frontend:latest
```

### 5. Deploy (`deploy.yml`)

**Triggers:**
- Version tags (v*.*.*)
- Manual workflow dispatch

**What it does:**
- Runs full test suite
- Builds backend and frontend
- Creates GitHub release
- Deploys to staging (automatic)
- Deploys to production (manual approval)

**Release process:**
```bash
# 1. Create a version tag
git tag -a v1.0.0 -m "Release version 1.0.0"
git push origin v1.0.0

# 2. GitHub Actions automatically:
#    - Runs tests
#    - Builds images
#    - Creates release
#    - Deploys to staging

# 3. Manually approve production deployment in GitHub
```

### 6. Code Quality (`code-quality.yml`)

**Triggers:**
- Push to `main` or `develop`
- Pull requests
- Weekly schedule (Sundays)

**What it does:**
- Security scanning with Bandit
- Dependency vulnerability checks
- Code coverage enforcement (>70%)
- Linting with flake8, pylint
- Type checking with mypy
- Import sorting checks
- Documentation validation

**Usage:**
```bash
# Runs automatically
# View reports in Actions artifacts
```

## Setup Instructions

### 1. Repository Setup

Enable GitHub Actions in your repository:
1. Go to Settings → Actions → General
2. Select "Allow all actions and reusable workflows"
3. Save changes

### 2. Container Registry Access

Enable GitHub Container Registry:
1. Go to Settings → Actions → General
2. Under "Workflow permissions", select "Read and write permissions"
3. Check "Allow GitHub Actions to create and approve pull requests"

### 3. Secrets Configuration

Add these secrets (Settings → Secrets and variables → Actions):

**Required:**
- `GITHUB_TOKEN` - Automatically provided

**Optional (for production):**
- `PRODUCTION_API_URL` - Production backend URL
- `OPENAI_API_KEY` - If using real LLM
- `ANTHROPIC_API_KEY` - Alternative LLM
- `DEPLOY_SSH_KEY` - For server deployment
- `DEPLOY_HOST` - Deployment server
- `DEPLOY_USER` - Deployment user

### 4. Branch Protection

Recommended branch protection rules for `main`:

1. Go to Settings → Branches
2. Add rule for `main`
3. Enable:
   - ✅ Require pull request reviews
   - ✅ Require status checks to pass
   - ✅ Require branches to be up to date
   - ✅ Include administrators

Required status checks:
- Backend Tests (Python 3.11)
- Frontend Tests (Node 18.x)
- Code Quality Checks

## Docker Deployment

### Using Docker Compose

1. **Setup environment:**
```bash
cp .env.docker.example .env
# Edit .env with your values
```

2. **Start services:**
```bash
docker-compose up -d
```

3. **View logs:**
```bash
docker-compose logs -f
```

4. **Stop services:**
```bash
docker-compose down
```

### Using Pre-built Images

1. **Pull images:**
```bash
docker pull ghcr.io/OWNER/REPO/backend:latest
docker pull ghcr.io/OWNER/REPO/frontend:latest
```

2. **Run backend:**
```bash
docker run -d \
  --name intellidoc-backend \
  -p 8000:8000 \
  --env-file .env \
  ghcr.io/OWNER/REPO/backend:latest
```

3. **Run frontend:**
```bash
docker run -d \
  --name intellidoc-frontend \
  -p 80:80 \
  ghcr.io/OWNER/REPO/frontend:latest
```

## Local Development vs CI

| Feature | Local | CI |
|---------|-------|-----|
| Python version | 3.11+ | 3.11, 3.12 |
| Node version | 18+ | 18.x, 20.x |
| Database | Local PostgreSQL | Docker PostgreSQL |
| Test execution | Manual | Automatic |
| Coverage enforcement | Optional | Required (>70%) |
| Linting | On save | On every push |

## Monitoring CI/CD

### View Workflow Runs

1. Go to Actions tab in GitHub
2. Select workflow from left sidebar
3. Click on a run to see details
4. View logs for each step

### Download Artifacts

1. Navigate to workflow run
2. Scroll to "Artifacts" section
3. Click to download:
   - Coverage reports
   - Build artifacts
   - Test results
   - Lint reports

### Check Coverage

Coverage is automatically reported:
- On PRs (as comment)
- In Codecov dashboard
- In workflow artifacts

## Troubleshooting

### Tests Failing in CI but Passing Locally

**Possible causes:**
- Different Python/Node versions
- Missing environment variables
- Database connection issues
- Time zone differences

**Solution:**
```bash
# Run with CI environment
docker run -it python:3.11-slim bash
pip install -r requirements.txt
pytest tests/
```

### Docker Build Fails

**Common issues:**
- Missing dependencies in requirements.txt
- File path case sensitivity (Windows vs Linux)
- Large image size

**Solution:**
```bash
# Build locally to test
docker build -t test-backend ./backend
docker run --rm test-backend python -c "import app; print('Success')"
```

### Deployment Not Triggering

**Check:**
1. Tag format: `v1.0.0` (not `1.0.0`)
2. Workflow file syntax
3. Branch protection settings
4. Required checks passed

### Container Registry Permission Denied

**Solution:**
1. Verify workflow has write permissions
2. Check organization/repository settings
3. Ensure GITHUB_TOKEN is valid

## Best Practices

### 1. Version Tags
```bash
# Semantic versioning
v1.0.0    # Major.Minor.Patch
v1.0.0-rc1  # Release candidate
v1.0.0-beta.1  # Beta release
```

### 2. Commit Messages
```bash
# Conventional commits
feat: add document batch upload
fix: resolve authentication timeout
docs: update API documentation
test: add integration tests
ci: improve build performance
```

### 3. Pull Requests
- Create feature branches
- Keep changes focused
- Wait for all checks to pass
- Request reviews
- Squash commits before merge

### 4. Secrets Management
- Never commit secrets
- Use environment variables
- Rotate secrets regularly
- Use separate secrets for staging/production

### 5. Monitoring
- Check workflow status daily
- Review coverage trends
- Address security alerts promptly
- Monitor artifact storage usage

## Advanced Configuration

### Custom Deployment

Edit `.github/workflows/deploy.yml`:

```yaml
deploy-custom:
  runs-on: ubuntu-latest
  steps:
    - name: Deploy to Kubernetes
      run: |
        kubectl set image deployment/intellidoc \
          backend=ghcr.io/${{ github.repository }}/backend:${{ github.sha }}
```

### Add Environment

1. Go to Settings → Environments
2. Create environment (staging/production)
3. Add protection rules
4. Configure secrets

### Cache Optimization

Workflows already use caching:
- Python dependencies (pip)
- Node dependencies (npm)
- Docker layers (buildx)

To clear cache:
- Re-run workflow with "Re-run jobs" → "Re-run all jobs"

## Cost Optimization

GitHub Actions includes free minutes:
- Public repos: Unlimited
- Private repos: 2,000 minutes/month (Free tier)

To optimize:
- Use job concurrency limits
- Cache dependencies
- Skip unnecessary jobs with path filters
- Use self-hosted runners for heavy workloads

## Support

For issues:
1. Check workflow logs
2. Review this guide
3. Check GitHub Actions documentation
4. Open an issue in the repository

---

**Last Updated:** 2024
**Workflow Version:** 1.0.0

