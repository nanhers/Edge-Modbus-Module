# main.py
import logging
from iot_client import run_iot_client  # Nueva función que levanta IoT Hub

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

logger = logging.getLogger(__name__)

if __name__ == "__main__":
    logger.info("🚀 Iniciando cliente Modbus + IoT Hub...")
    run_iot_client()
