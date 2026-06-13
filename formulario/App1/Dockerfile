#imagen de python
FROM python:latest

#Copia el archivo al contenedor
COPY . .

#Para ejecutar comandos
RUN pip install flask
RUN pip install mysql-connector-python

#puerto del contenedor
EXPOSE 5000

#ejecutar la aplicacion
CMD ["python", "app2.py"]