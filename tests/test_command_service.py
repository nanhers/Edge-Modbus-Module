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

# Test: comando exitoso 
def test_comando_exitoso():  
    modbus = MockModbusHandler(should_connect=True, write_success=True)
    service = CommandService(modbus)

    payload = {"comando": "reiniciar"}
    response, status = service.comando(payload)
    assert status == 200
    assert response["resultado"] == "ok"
    assert response["accion"] == "reiniciar"

# Test: comando no soportado
def test_comando_no_soportado():
    modbus = MockModbusHandler(should_connect=True)
    service = CommandService(modbus)

    payload = {"comando": "no_existe"}
    response, status = service.comando(payload)
    assert status == 404
    assert response["resultado"] == "fallo"
    assert response["mensaje"] == "Comando no soportado"

# Test: falta campo comando
def test_comando_falta_campo():
    modbus = MockModbusHandler(should_connect=True)
    service = CommandService(modbus)

    payload = {}
    response, status = service.comando(payload)
    assert status == 400
    assert response["resultado"] == "fallo"
    assert "Falta el campo 'comando'" in response["mensaje"]

# Test: fallo de conexión
def test_comando_fallo_conexion():
    modbus = MockModbusHandler(should_connect=False)
    service = CommandService(modbus)

    payload = {"comando": "reiniciar"}
    response, status = service.comando(payload)
    assert status == 500
    assert response["resultado"] == "fallo"
    assert "No se pudo conectar" in response["mensaje"] 

# Test: fallo de escritura
def test_comando_fallo_escritura():
    modbus = MockModbusHandler(should_connect=True, write_success=False)
    service = CommandService(modbus)

    payload = {"comando": "reiniciar"}
    response, status = service.comando(payload)
    assert status == 500
    assert response["resultado"] == "fallo"
    assert "Error Modbus" in response["mensaje"]


