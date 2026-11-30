# README

## Titulo y descripcion

Tareas de las practicas

## Requisitos e instalacion

Instalar Docker 
sudo apt install docker-compose

## Instrucciones de uso

Para levantar la tarea de python hacer los siguientes comandos dentro de la carpeta del proyecto

docker build -t app-test .

y luego

docker run -d -p 5000:5000 app-test
