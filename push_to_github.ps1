# Script to push calculator to GitHub
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Push Calculator to GitHub" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if already has remote
$hasRemote = git remote | Select-String -Pattern "origin"
if ($hasRemote) {
    Write-Host "Remote 'origin' already exists." -ForegroundColor Yellow
    $overwrite = Read-Host "Do you want to overwrite it? (y/n)"
    if ($overwrite -ne "y") {
        Write-Host "Aborted." -ForegroundColor Red
        exit
    }
    git remote remove origin
}

Write-Host ""
Write-Host "Option 1: Using GitHub CLI (Recommended)" -ForegroundColor Green
Write-Host "----------------------------------------" -ForegroundColor Green
Write-Host "1. First, authenticate with GitHub:" -ForegroundColor White
Write-Host "   gh auth login" -ForegroundColor Yellow
Write-Host ""
Write-Host "2. Then create and push the repository:" -ForegroundColor White
Write-Host "   gh repo create engineers-calculator --public --source=. --remote=origin --push" -ForegroundColor Yellow
Write-Host ""

Write-Host "Option 2: Manual GitHub Setup" -ForegroundColor Green
Write-Host "-----------------------------" -ForegroundColor Green
Write-Host "1. Go to https://github.com/new" -ForegroundColor White
Write-Host "2. Create a new repository named 'engineers-calculator'" -ForegroundColor White
Write-Host "3. DO NOT initialize with README, .gitignore, or license" -ForegroundColor White
Write-Host "4. Copy the repository URL" -ForegroundColor White
Write-Host "5. Run these commands:" -ForegroundColor White
Write-Host ""
Write-Host "   git remote add origin https://github.com/YOUR_USERNAME/engineers-calculator.git" -ForegroundColor Yellow
Write-Host "   git branch -M main" -ForegroundColor Yellow
Write-Host "   git push -u origin main" -ForegroundColor Yellow
Write-Host ""

$choice = Read-Host "Do you want to proceed with Option 1 (GitHub CLI)? (y/n)"
if ($choice -eq "y") {
    Write-Host ""
    Write-Host "Starting GitHub authentication..." -ForegroundColor Cyan
    gh auth login
    if ($LASTEXITCODE -eq 0) {
        Write-Host ""
        Write-Host "Creating repository and pushing..." -ForegroundColor Cyan
        gh repo create engineers-calculator --public --source=. --remote=origin --push
        if ($LASTEXITCODE -eq 0) {
            Write-Host ""
            Write-Host "Success! Repository pushed to GitHub!" -ForegroundColor Green
            gh repo view --web
        }
    }
} else {
    Write-Host ""
    Write-Host "Please follow Option 2 instructions above." -ForegroundColor Yellow
}
