# modbus_handler.py
import logging
from pymodbus.client.sync import ModbusTcpClient

logger = logging.getLogger(__name__)

class ModbusHandler:
    """Encapsula la conexión y operaciones Modbus TCP"""

    def __init__(self, host: str, port: int, unit: int = 1):
        self.host = host
        self.port = port
        self.unit = unit
        self.client = ModbusTcpClient(host, port=port)

    def connect(self):
        try:
            if not self.client.connect():
                return False, f"No se pudo conectar a {self.host}:{self.port}"
            return True, "Conexión exitosa"
        except Exception as e:
            logger.error(f"Error conectando a Modbus: {e}")
            return False, str(e)

    def close(self):
        try:
            self.client.close()
        except Exception as e:
            logger.warning(f"Error cerrando cliente Modbus: {e}")

    def write_register(self, address: int, value: int) -> bool:
        try:
            result = self.client.write_register(address, value, unit=self.unit)
            return not result.isError()
        except Exception as e:
            logger.error(f"Error al escribir en HR[{address}]: {e}")
            return False

    def read_register(self, address: int, count: int = 1):
        try:
            result = self.client.read_holding_registers(address, count, unit=self.unit)
            if result.isError():
                return None
            return result  # objeto con .registers
        except Exception as e:
            logger.error(f"Error al leer HR[{address}]: {e}")
            return None
