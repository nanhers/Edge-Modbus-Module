# iot_client.py
import logging
from azure.iot.device import IoTHubModuleClient, MethodResponse

logger = logging.getLogger(__name__)

class IoTClient:
    def __init__(self, command_service):
        self.client = IoTHubModuleClient.create_from_edge_environment()
        self.command_service = command_service

    def _method_request_handler(self, method_request):
        logger.info(f"Recibido método: {method_request.name}")
        func = getattr(self.command_service, method_request.name, None)

        if callable(func):
            payload, status = func(method_request.payload)
        else:
            payload, status = {"mensaje": "Método no soportado"}, 404

        response = MethodResponse.create_from_method_request(method_request, status, payload)
        self.client.send_method_response(response)

    def run(self):
        self.client.on_method_request_received = self._method_request_handler
        logger.info("Esperando métodos directos de IoT Hub (Edge Module)...")
        try:
            self.client.connect()
            while True:
                pass
        except KeyboardInterrupt:
            logger.info("Deteniendo cliente...")
            self.client.shutdown()
