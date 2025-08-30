import logging
from pymodbus.client.sync import ModbusTcpClient
from interfaces import IModbusHandler

logger = logging.getLogger(__name__)

class ModbusHandler(IModbusHandler):
    """Implementación concreta usando pymodbus"""

    def __init__(self, host: str, port: int, unit: int = 1, timeout: int = 10):
        self.host = host
        self.port = port
        self.unit = unit
        # Inicializamos el cliente desde el inicio
        self.client = ModbusTcpClient(host, port=port, timeout=timeout)

    def connect(self) -> tuple[bool, str]:
        """Intenta conectar al servidor Modbus TCP"""
        logger.debug("Intentando conectar a %s:%s (unit=%s)", self.host, self.port, self.unit)
        if not self.client.connect():
            return False, f"No se pudo conectar a {self.host}:{self.port}"
        logger.info("Conectado correctamente a %s:%s", self.host, self.port)
        return True, "Conectado correctamente"

    def close(self) -> None:
        """Cierra la conexión"""
        if self.client:
            logger.debug("Cerrando conexión Modbus")
            self.client.close()

    def write_register(self, address: int, value: int) -> bool:
        """Escribe en un registro Holding"""
        logger.info("Escribiendo valor=%s en address=%s (unit=%s)", value, address, self.unit)
        # pymodbus intentará conectarse automáticamente si no está conectado
        result = self.client.write_register(address, value, unit=self.unit)
        if result.isError():
            logger.error("Error en write_register: %s", result)
            return False
        logger.info("Escritura Modbus exitosa")
        
        return True