@echo off
title Proyecto Laberintos

echo ========================================
echo       PROYECTO LABERINTOS
echo ========================================
echo.

echo [1/3] Creando entorno virtual...
python -m venv .venv

if errorlevel 1 (
    echo.
    echo ERROR: No se pudo crear el entorno virtual.
    echo Verifica que Python este instalado.
    pause
    exit /b 1
)

echo.
echo [2/3] Instalando dependencias...
call .venv\Scripts\activate.bat

python -m pip install --upgrade pip
python -m pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo ERROR: No se pudieron instalar las dependencias.
    pause
    exit /b 1
)

echo.
echo [3/3] Ejecutando el programa...
echo.

python Proyecto-Laberintos\main.py

pause