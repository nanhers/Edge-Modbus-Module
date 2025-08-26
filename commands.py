# commands.py
from modbus_handler import ModbusHandler

class ModbusCommandService:
    def __init__(self, host="192.168.100.7", port=5020, unit=1):
        self.host = host
        self.port = port
        self.unit = unit

    def reiniciar(self, payload=None):
        modbus = ModbusHandler(self.host, self.port, self.unit)
        success, msg = modbus.connect()
        if not success:
            return {"resultado": "fallo", "mensaje": msg}, 500

        if modbus.write_register(1, 1):
            response, status = {"resultado": "ok", "accion": "reiniciar"}, 200
        else:
            response, status = {"resultado": "fallo", "mensaje": "Error Modbus"}, 500

        modbus.close()
        return response, status

    def leer_valor(self, payload=None):
        modbus = ModbusHandler(self.host, self.port, self.unit)
        success, msg = modbus.connect()
        if not success:
            return {"resultado": "fallo", "mensaje": msg}, 500

        value = modbus.read_register(0)
        if value is not None and hasattr(value, "registers"):
            response, status = {"resultado": "ok", "HR[0]": value.registers[0]}, 200
        else:
            response, status = {"resultado": "fallo", "mensaje": "Error Modbus"}, 500

        modbus.close()
        return response, status
