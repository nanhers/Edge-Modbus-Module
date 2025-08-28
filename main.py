import logging
from modbus_handler import ModbusHandler
from commands import CommandService
from iot_client import IoTClient

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
)
logger = logging.getLogger(__name__)

def main():
    # Crear Modbus
    modbus = ModbusHandler("192.168.100.7", 5020)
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
