# GitHub Repository Setup

Your local Git repository is ready! Follow these steps to push it to GitHub.

## Quick Setup (Using GitHub CLI)

1. **Authenticate with GitHub:**
   ```powershell
   gh auth login
   ```
   Follow the prompts to authenticate.

2. **Create and push repository:**
   ```powershell
   gh repo create engineers-calculator --public --source=. --remote=origin --push
   ```

Or run the helper script:
```powershell
.\push_to_github.ps1
```

## Manual Setup

1. **Create a new repository on GitHub:**
   - Go to https://github.com/new
   - Repository name: `engineers-calculator`
   - Choose Public or Private
   - **DO NOT** initialize with README, .gitignore, or license
   - Click "Create repository"

2. **Add remote and push:**
   ```powershell
   git remote add origin https://github.com/YOUR_USERNAME/engineers-calculator.git
   git branch -M main
   git push -u origin main
   ```

Replace `YOUR_USERNAME` with your GitHub username.

## Current Repository Status

✅ Git repository initialized
✅ All files committed
✅ Ready to push

## Files Included

- `calculator.py` - Main calculator application
- `build_exe.py` - Build script for executable
- `build_exe.bat` - Windows batch build script
- `README.md` - Documentation
- `.gitignore` - Git ignore rules
- Other supporting files

## After Pushing

Once pushed, your repository will be available at:
`https://github.com/YOUR_USERNAME/engineers-calculator`
