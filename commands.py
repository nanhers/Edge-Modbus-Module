import logging
from interfaces import ICommandService, IModbusHandler

logger = logging.getLogger(__name__)

class CommandService(ICommandService):
    """Servicio que ejecuta comandos Modbus usando un handler"""

    def __init__(self, modbus_client: IModbusHandler):
        self.modbus = modbus_client

    def reiniciar(self, payload=None):
        """Ejecuta el comando reiniciar"""
        logger.info("Ejecutando comando 'reiniciar' con payload=%s", payload)
        try:
            connected, msg = self.modbus.connect()
            if not connected:
                logger.error("Fallo de conexión: %s", msg)
                return {"resultado": "fallo", "mensaje": msg}, 500

            ok = self.modbus.write_register(1, 1)
            if ok:
                logger.info("Comando 'reiniciar' ejecutado correctamente")
                return {"resultado": "ok", "accion": "reiniciar"}, 200
            else:
                logger.error("Error al escribir en registro Modbus")
                return {"resultado": "fallo", "mensaje": "Error Modbus"}, 500
        except Exception as e:
            logger.exception("Excepción ejecutando reiniciar")
            return {"resultado": "fallo", "mensaje": str(e)}, 500
