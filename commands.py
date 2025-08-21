# commands.py
from modbus_handler import ModbusHandler

modbus = ModbusHandler("192.168.100.7", 5020, 1)

def reiniciar(payload=None):
    success, msg = modbus.connect()
    if not success:
        return {"resultado": "fallo", "mensaje": msg}, 500
    if modbus.write_register(1, 1):
        response = {"resultado": "ok", "accion": "reiniciar"}
        status = 200
    else:
        response = {"resultado": "fallo", "mensaje": "Error Modbus"}
        status = 500
    modbus.close()
    return response, status

def leer_valor(payload=None):
    success, msg = modbus.connect()
    if not success:
        return {"resultado": "fallo", "mensaje": msg}, 500
    value = modbus.read_register(0)
    if value:
        return {"resultado": "ok", "HR[0]": value.registers[0]}, 200
    return {"resultado": "fallo", "mensaje": "Error Modbus"}, 500

# Diccionario de métodos directos
METHODS = {
    "reiniciar": reiniciar,
    "leer_valor": leer_valor,
}
