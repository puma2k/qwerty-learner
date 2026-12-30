@echo off
cd /d "%~dp0"
where node >nul 2>nul
if errorlevel 1 (
  echo Chua cai Node.js. Hay tai ban LTS tai https://nodejs.org roi chay lai.
  pause
  exit /b 1
)
if not exist node_modules\vite (
  call npx --yes yarn@1.22.22 install --frozen-lockfile --ignore-scripts
  if errorlevel 1 (
    echo Cai thu vien that bai. Hay kiem tra mang roi chay lai.
    pause
    exit /b 1
  )
)
node node_modules\vite\bin\vite.js --port 5173 --open
pause
