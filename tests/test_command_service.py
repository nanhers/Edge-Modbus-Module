import pytest
from commands import CommandService
from interfaces import IModbusHandler

# Mock para simular Modbus 
class MockModbusHandler(IModbusHandler):
    def __init__(self, should_connect=True, write_success=True):
        self.should_connect = should_connect
        self.write_success = write_success


    def connect(self):
        if self.should_connect:
            return True, "Conectado correctamente"
        else:
            return False, "No se pudo conectar"

    def close(self):
        pass

    def write_register(self, address: int, value: int) -> bool:
        return self.write_success

# Test: reiniciar éxitoso
def test_reiniciar_exitoso():  
    modbus = MockModbusHandler(should_connect=True, write_success=True)
    service = CommandService(modbus)

    payload, status = service.reiniciar()
    assert status == 200
    assert payload["resultado"] == "ok"
    assert payload["accion"] == "reiniciar"

# Test: fallo de conexión
def test_reiniciar_fallo_conexion():
    modbus = MockModbusHandler(should_connect=False)
    service = CommandService(modbus)

    payload, status = service.reiniciar()
    assert status == 500
    assert payload["resultado"] == "fallo"
    assert "No se pudo conectar" in payload["mensaje"]

# Test: fallo de escritura
def test_reiniciar_fallo_escritura():
    modbus = MockModbusHandler(should_connect=True, write_success=False)
    service = CommandService(modbus)

    payload, status = service.reiniciar()
    assert status == 500
    assert payload["resultado"] == "fallo"
    assert "Error Modbus" in payload["mensaje"]

