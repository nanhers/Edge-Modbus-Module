# Imagen base de Python
FROM python:3.11-slim

# Establecer directorio de trabajo dentro del contenedor
WORKDIR /app

# Copiar archivos del proyecto al contenedor
COPY requirements.txt .
COPY modbus_handler.py .
COPY main.py .

# Instalar dependencias
RUN pip install --no-cache-dir -r requirements.txt

# Ejecutar el script principal
CMD ["python", "-u", "main.py"]
