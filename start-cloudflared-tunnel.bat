@echo off
cd /d E:\EduAgent
start "EduAgent backend" "D:\software\anaconda\envs\edu_agent\Scripts\uvicorn.exe" backend.main:app --host 0.0.0.0 --port 8000
start "EduAgent frontend" cmd /c "cd /d E:\EduAgent\frontend && npm run dev"
start "EduAgent cloudflared tunnel" docker run --rm cloudflare/cloudflared:latest tunnel --no-autoupdate --url http://host.docker.internal:3000
echo Started backend, frontend and Cloudflared tunnel.
echo The tunnel window will print a new https://xxx.trycloudflare.com URL after each restart.
pause
