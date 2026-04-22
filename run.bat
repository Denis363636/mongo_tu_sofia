@echo off
cd /d "%~dp0"
echo Starting Event Planner...
call .venv\Scripts\python.exe main.py
pause
