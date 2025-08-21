# iot_client.py
import logging
from azure.iot.device import IoTHubModuleClient, MethodResponse
from commands import METHODS  # Todas las funciones Modbus

logger = logging.getLogger(__name__)

def method_request_handler(method_request, client):
    logger.info(f"Recibido método: {method_request.name}")
    func = METHODS.get(method_request.name)
    if func:
        payload, status = func(method_request.payload)
    else:
        payload, status = {"mensaje": "Método no soportado"}, 404

    response = MethodResponse.create_from_method_request(method_request, status, payload)
    client.send_method_response(response)

def run_iot_client():
    # Crear cliente como módulo de Edge (sin connection string hardcodeado)
    client = IoTHubModuleClient.create_from_edge_environment()
    client.on_method_request_received = lambda req: method_request_handler(req, client)

    logger.info("Esperando métodos directos de IoT Hub (Edge Module)...")
    try:
        client.connect()
        while True:
            pass
    except KeyboardInterrupt:
        logger.info("Deteniendo cliente...")
        client.shutdown()
