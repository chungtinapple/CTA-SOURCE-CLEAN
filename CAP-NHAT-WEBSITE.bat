@echo off
chcp 65001 >nul
cd /d "%~dp0"
py -3 tools/xuat-ban.py
if errorlevel 1 echo Thao tac chua hoan tat. Doc thong bao loi o tren.
pause
