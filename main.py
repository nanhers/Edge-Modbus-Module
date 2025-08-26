# main.py
import logging
from commands import ModbusCommandService
from iot_client import IoTClient  

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

logger = logging.getLogger(__name__)

if __name__ == "__main__":
    logger.info("🚀 Iniciando cliente Modbus + IoT Hub...")

    # Crear servicios
    commands = ModbusCommandService()
    iot_client = IoTClient(command_service=commands)
    
    # Correr el cliente IoT
    iot_client.run()