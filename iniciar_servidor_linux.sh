#!/bin/bash
# ==============================================================================
# SISECOG - Lanzador de Producción para Servidor Linux
# ==============================================================================
if [ -d "venv" ]; then
    source venv/bin/activate
elif [ -d "../venv" ]; then
    source ../venv/bin/activate
fi

# Instalar gunicorn si no está
pip install gunicorn --quiet

echo "============================================================"
echo "  Iniciando SISECOG en Producción (Gunicorn)..."
echo "  Arquitectura: Betzabeth Viloria (@Betzy1919)"
echo "============================================================"
exec gunicorn -w 4 -b 0.0.0.0:5000 --timeout 120 run:app
