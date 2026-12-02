@echo off
chcp 65001 >nul
title SISECOG - Servidor de Producción
color 0b
echo ===================================================================
echo   SISECOG - CONTROL Y GESTION (MODO SERVIDOR)
echo   Arquitectura: Betzabeth Viloria (@Betzy1919)
echo ===================================================================
echo.
if exist "..\venv\Scripts\python.exe" (
    set "PYTHON_EXE=..\venv\Scripts\python.exe"
) else if exist "venv\Scripts\python.exe" (
    set "PYTHON_EXE=venv\Scripts\python.exe"
) else (
    set "PYTHON_EXE=python"
)

echo Usando ejecutor: %PYTHON_EXE%
echo Iniciando servidor en: http://0.0.0.0:5000 ...
%PYTHON_EXE% run.py
pause
