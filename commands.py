import logging
from interfaces import ICommandService, IModbusHandler

logger = logging.getLogger(__name__)

class CommandService(ICommandService):
    """Servicio que ejecuta comandos Modbus usando un handler"""

    def __init__(self, modbus_client: IModbusHandler):
        self.modbus = modbus_client

        self._commands = {
            "reiniciar": self._reiniciar,
        }
    
    def comando(self, payload: dict):
        """Ejecuta el comando comando"""
        logger.info("Ejecutando comando 'comando' con payload=%s", payload)
        cmd = payload.get("comando")

        if not cmd:
            logger.warning("No se proporcionó ningún comando en el payload")
            return {"resultado": "fallo", "mensaje": "Falta el campo 'comando' en el JSON"}, 400

        try:
            connected, msg = self.modbus.connect()
            if not connected:
                logger.error("Fallo de conexión: %s", msg)
                return {"resultado": "fallo", "mensaje": msg}, 500

            
            func = self._commands.get(cmd)

            if not func:
                logger.warning("Comando no soportado: %s", cmd)
                return {"resultado": "fallo", "mensaje": "Comando no soportado"}, 404
            
            return func(payload)

        except Exception as e:
            logger.exception("Excepción ejecutando comando")
            return {"resultado": "fallo", "mensaje": str(e)}, 500
        
        finally:
            self.modbus.close() 

    def _reiniciar(self, payload: dict):
        """Ejecuta el comando reiniciar"""
        logger.info("Ejecutando comando 'reiniciar' con payload=%s", payload)
        try:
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
