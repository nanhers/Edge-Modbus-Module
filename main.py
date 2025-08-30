import logging
from modbus_handler import ModbusHandler
from commands import CommandService
from iot_client import IoTClient
import os 

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
)
logger = logging.getLogger(__name__)

def main():
    # Leer variables de entorno
    modbus_ip = os.getenv("MODBUS_IP")
    modbus_port = os.getenv("MODBUS_PORT")

    #validar variables de entorno
    if not modbus_ip or not modbus_port:
        logger.error("Faltan variables de entorno MODBUS_IP o MODBUS_PORT")
        return
    
    #convertir puerto a entero
    try:
        modbus_port = int(modbus_port)
    except ValueError:
        logger.error("La variable de entorno MODBUS_PORT debe ser un número entero")
        return
    
    modbus = ModbusHandler(modbus_ip, modbus_port)
    connected, msg = modbus.connect()
    if not connected:
        logger.error("No se pudo conectar al esclavo Modbus: %s", msg)
        modbus.close()
        return

    # Crear servicio de comandos
    service = CommandService(modbus)

    # Crear cliente IoT
    iot_client = IoTClient(service)

    try:
        iot_client.run()
    finally:
        modbus.close()
        logger.info("Cliente detenido y conexión Modbus cerrada")

if __name__ == "__main__":
    main()
