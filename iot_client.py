import logging
from azure.iot.device import IoTHubModuleClient, MethodResponse

logger = logging.getLogger(__name__)

class IoTClient:
    def __init__(self, command_service):
        self.client = IoTHubModuleClient.create_from_edge_environment()
        self.command_service = command_service

    def _method_request_handler(self, method_request):
        logger.info("Recibido método directo: %s con payload=%s",
                    method_request.name, method_request.payload)
        func = getattr(self.command_service, method_request.name, None)

        if callable(func):
            try:
                payload, status = func(method_request.payload)
            except Exception as e:
                logger.exception("Error ejecutando método %s", method_request.name)
                payload, status = {"mensaje": str(e)}, 500
        else:
            logger.warning("Método no soportado: %s", method_request.name)
            payload, status = {"mensaje": "Método no soportado"}, 404

        response = MethodResponse.create_from_method_request(
            method_request, status, payload
        )
        self.client.send_method_response(response)
        logger.info("Respuesta enviada a IoT Hub: status=%s, payload=%s", status, payload)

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
