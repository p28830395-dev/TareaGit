# Dockerfile

# Usa python como imagen base
FROM python

# Definir el directorio de trabajo dentro del contenedor
WORKDIR /app

# Documentos a copiar
COPY . /app

# Instalar requisitos
RUN pip install --no-cache-dir -r requirements.txt

# RUN apt-get install python3-tk

#RUN apt-get update && apt-get install -y python3-tk

# Definir comando para ejecutar aplicacion
CMD ["python", "app.py"]
