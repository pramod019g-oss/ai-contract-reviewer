@echo off
echo ==========================================
echo   AI Contract Reviewer - Push to GitHub
echo ==========================================
echo.
set /p TOKEN=Paste your GitHub token and press Enter: 
echo.
echo Step 1: Creating GitHub repository...
curl -s -X POST https://api.github.com/user/repos ^
  -H "Authorization: token %TOKEN%" ^
  -H "Content-Type: application/json" ^
  -d "{\"name\":\"ai-contract-reviewer\",\"description\":\"AI-powered contract reviewer with risk analysis using GPT-4\",\"private\":false}" > nul
echo Done!
echo.
echo Step 2: Pushing code to GitHub...
git remote remove origin 2>nul
git remote add origin https://%TOKEN%@github.com/pramod019g-oss/ai-contract-reviewer.git
git push -u origin main
echo.
echo ==========================================
echo   SUCCESS! Your repo is live at:
echo   https://github.com/pramod019g-oss/ai-contract-reviewer
echo ==========================================
pause
