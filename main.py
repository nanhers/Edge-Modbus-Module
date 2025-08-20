import logging
from modbus_handler import ModbusHandler

# Configuración del logging
logging.basicConfig(
    level=logging.DEBUG,  # Cambia a DEBUG si quieres más detalle
    format='%(asctime)s [%(levelname)s] %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger(__name__)


def main():
    logger.info("🚀 Iniciando cliente Modbus...")
    modbus = ModbusHandler(host="192.168.100.7", port=5020, unit=1)

    success, msg = modbus.connect()
    if not success:
        logger.error(msg)
        return

    logger.info(msg)

    # Leer HR[0]
    value = modbus.read_register(0)
    if value:
        logger.info(f"Valor leído HR[0]: {value.registers[0]}")
    else:
        logger.warning("Error al leer HR[0]")

    # Escribir en HR[1]
    if modbus.write_register(1, 1):
        logger.info("Escribí 1 en HR[1] (comando reinicio)")
    else:
        logger.warning("Error al escribir en HR[1]")

    modbus.close()
    logger.info("Conexión Modbus cerrada")


if __name__ == "__main__":
    main()
