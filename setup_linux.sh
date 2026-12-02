#!/bin/bash

# =================================================================
# Script de Configuración SISECOG para Ubuntu/Debian
# =================================================================

# Colores para la salida
GREEN='\033[0;32m'
NC='\033[0m'

echo -e "${GREEN}>>> Actualizando sistema e instalando dependencias...${NC}"
sudo apt update
sudo apt install -y python3-pip python3-venv nginx postgresql postgresql-contrib git libpq-dev

echo -e "${GREEN}>>> Configurando PostgreSQL...${NC}"
# Modificar el usuario postgres para cambiar su contraseña, crear base de datos y otorgar permisos
sudo -u postgres psql -c "ALTER USER postgres WITH PASSWORD '230386';"
sudo -u postgres psql -c "CREATE DATABASE \"SIS_SISECOG\";" || echo "La base de datos ya existe o no se pudo crear."
sudo -u postgres psql -c "GRANT ALL PRIVILEGES ON DATABASE \"SIS_SISECOG\" TO postgres;"

echo -e "${GREEN}>>> Preparando el entorno de la aplicación...${NC}"
# Asumimos que el script se ejecuta dentro de la carpeta del proyecto
python3 -m venv venv
source venv/bin/activate

# Asegurar que gunicorn, psycopg2 y python-dotenv estén instalados
pip install --upgrade pip
pip install gunicorn python-dotenv
if [ -f requirements.txt ]; then
    pip install -r requirements.txt
fi

# Crear directorio de subidas (uploads) y asignar permisos
mkdir -p app/static/uploads
chmod -R 775 app/static/uploads

echo -e "${GREEN}>>> Inicializando la base de datos y sembrando datos...${NC}"
# Crear tablas e insertar roles y administrador iniciales
python init_db.py
# Opcional: Sembrar datos de prueba adicionales
if [ -f seed_data.py ]; then
    python seed_data.py
fi

echo -e "${GREEN}>>> Creando archivo de servicio Gunicorn...${NC}"
USER=$(whoami)
PWD=$(pwd)

cat <<EOF | sudo tee /etc/systemd/system/sisecog.service
[Unit]
Description=Gunicorn instance to serve SISECOG
After=network.target

[Service]
User=$USER
Group=www-data
WorkingDirectory=$PWD
Environment="PATH=$PWD/venv/bin"
ExecStart=$PWD/venv/bin/gunicorn --workers 3 --bind unix:sisecog.sock -m 007 run:app

[Install]
WantedBy=multi-user.target
EOF

echo -e "${GREEN}>>> Configurando Nginx...${NC}"
cat <<EOF | sudo tee /etc/nginx/sites-available/sisecog
server {
    listen 80;
    server_name _; # Cambia esto por tu dominio o IP pública

    location / {
        include proxy_params;
        proxy_pass http://unix:$PWD/sisecog.sock;
    }

    location /static/ {
        alias $PWD/app/static/;
    }
}
EOF

sudo ln -sf /etc/nginx/sites-available/sisecog /etc/nginx/sites-enabled
sudo nginx -t && sudo systemctl restart nginx

echo -e "${GREEN}>>> Iniciando servicios...${NC}"
sudo systemctl daemon-reload
sudo systemctl start sisecog
sudo systemctl enable sisecog

echo -e "${GREEN}=================================================================${NC}"
echo -e "${GREEN}¡CONFIGURACIÓN COMPLETADA!${NC}"
echo -e "Accede a la IP de tu servidor para ver el sistema."
echo -e "Recuerda configurar tu .env con las claves necesarias."
echo -e "${GREEN}=================================================================${NC}"
