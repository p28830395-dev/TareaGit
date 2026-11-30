# Dockerfile

# Usa python como imagen base
FROM python

# Definir el directorio de trabajo dentro del contenedor
WORKDIR /app

# Documentos a copiar
COPY . /app

# Instalar requisitos
RUN pip install --no-cache-dir -r requirements.txt

# Definir comando para ejecutar aplicacion
CMO ["python", "app.py"]
