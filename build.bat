@echo off
cd /d "%~dp0"

py -3.15 --version >nul 2>&1
if errorlevel 1 (
    echo Python 3.15가 설치되어 있지 않습니다. 'py -0'으로 목록을 확인하세요.
    pause
    exit /b 1
)

if not exist venv\Scripts\python.exe py -3.15 -m venv venv
if errorlevel 1 goto fail

venv\Scripts\python.exe build.py
if errorlevel 1 goto fail

echo.
echo 빌드 완료: dist\
pause
exit /b 0

:fail
echo.
echo 빌드 실패
pause
exit /b 1