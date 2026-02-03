# Push to Docker Hub Script

# Instructions:
# 1. Login to Docker Hub: docker login
# 2. Run this script: .\push-to-dockerhub.ps1
# 3. Enter your Docker Hub username when prompted

param(
    [Parameter(Mandatory=$true)]
    [string]$DockerHubUsername
)

$imageName = "deepfake-api"
$tag = "latest"

Write-Host "Building Docker image..." -ForegroundColor Green
docker build -t ${imageName}:${tag} .

if ($LASTEXITCODE -eq 0) {
    Write-Host "Tagging image for Docker Hub..." -ForegroundColor Green
    docker tag ${imageName}:${tag} ${DockerHubUsername}/${imageName}:${tag}
    
    Write-Host "Pushing to Docker Hub..." -ForegroundColor Green
    docker push ${DockerHubUsername}/${imageName}:${tag}
    
    if ($LASTEXITCODE -eq 0) {
        Write-Host "Successfully pushed to Docker Hub!" -ForegroundColor Green
        Write-Host "Pull command: docker pull ${DockerHubUsername}/${imageName}:${tag}" -ForegroundColor Cyan
    } else {
        Write-Host "Failed to push to Docker Hub" -ForegroundColor Red
    }
} else {
    Write-Host "Failed to build Docker image" -ForegroundColor Red
}
