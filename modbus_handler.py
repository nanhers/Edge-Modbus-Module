import logging
from pymodbus.client.sync import ModbusTcpClient

logger = logging.getLogger(__name__)

class ModbusHandler:
    """Encapsula la conexión y operaciones Modbus"""

    def __init__(self, host: str, port: int, unit: int = 1):
        self.host = host
        self.port = port
        self.unit = unit
        self.client = ModbusTcpClient(host, port=port)
        logger.debug(f"ModbusHandler inicializado con host={host}, port={port}, unit={unit}")


    def connect(self):
        """Intenta conectar y devuelve True/False + mensaje de error"""
        try:
            logger.debug("Intentando conectar al servidor Modbus...")
            if self.client.connect():
                logger.debug("TCP handshake OK, verificando respuesta del esclavo...")
                rr = self.client.read_holding_registers(0, 1, unit=self.unit)
                if rr.isError():
                    logger.warning("TCP OK pero el esclavo no responde a Modbus")
                    return False, "TCP OK pero el esclavo no responde a Modbus"
                logger.info("Conexión establecida y esclavo responde")
                return True, "Conexión establecida y esclavo responde"
            else:
                logger.error("No se pudo conectar: el TCP handshake falló")
                return False, "No se pudo conectar: el TCP handshake falló"
        except socket.timeout:
            logger.error("Tiempo de conexión agotado")
            return False, "Tiempo de conexión agotado"
        except ConnectionRefusedError:
            logger.error("Conexión rechazada: puerto cerrado o dispositivo no responde")
            return False, "Conexión rechazada: puerto cerrado o dispositivo no responde"
        except Exception as e:
            logger.exception(f"Error inesperado: {e}")
            return False, f"Error inesperado: {e}"


    def read_register(self, address: int, count: int = 1):
        """Lee registros holding"""
        logger.debug(f"Leyendo {count} registro(s) desde HR[{address}]")
        rr = self.client.read_holding_registers(address, count, unit=self.unit)
        if rr.isError():
            logger.warning(f"Error al leer HR[{address}]")
            return None
        logger.debug(f"Valor(s) leído(s) HR[{address}]: {rr.registers}")
        return rr

    def write_register(self, address: int, value: int):
        """Escribe en un holding register"""
        logger.debug(f"Escribiendo valor {value} en HR[{address}]")
        rq = self.client.write_register(address, value, unit=self.unit)
        if rq.isError():
            logger.warning(f"Error al escribir {value} en HR[{address}]")
            return None
        logger.debug(f"Valor {value} escrito en HR[{address}] correctamente")
        return rq

    def close(self):
        """Cierra la conexión"""
        self.client.close()
        logger.info("Conexión Modbus cerrada")

    def ensure_connected(self):
        """Intenta conectar si no está conectado"""
        if not self.client.connect():
            logger.warning("No se pudo reconectar al esclavo")
            return False
        return True