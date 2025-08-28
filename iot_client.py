# iot_client.py
import logging
from azure.iot.device import IoTHubModuleClient, MethodResponse
from interfaces import IIoTClient, ICommandService

logger = logging.getLogger(__name__)

class IoTClient(IIoTClient):
    """Cliente IoT Edge que recibe métodos directos y llama al CommandService"""

    def __init__(self, command_service: ICommandService):
        self.client = IoTHubModuleClient.create_from_edge_environment()
        self.command_service = command_service

    def _method_request_handler(self, method_request):
        logger.info("➡️ Recibido método directo: %s con payload=%s",
                    method_request.name, method_request.payload)

        # Busca si el servicio de comandos tiene el método solicitado
        func = getattr(self.command_service, method_request.name, None)

        if callable(func):
            try:
                payload, status = func(method_request.payload)
            except Exception as e:
                logger.exception("❌ Error ejecutando método %s", method_request.name)
                payload, status = {"mensaje": str(e)}, 500
        else:
            logger.warning("⚠️ Método no soportado: %s", method_request.name)
            payload, status = {"mensaje": "Método no soportado"}, 404

        # Crear y enviar la respuesta
        response = MethodResponse.create_from_method_request(
            method_request, status, payload
        )
        try:
            self.client.send_method_response(response)
            logger.info("📤 Respuesta enviada a IoT Hub: status=%s, payload=%s", status, payload)
        except Exception as e:
            logger.error("❌ Error enviando respuesta: %s", e)

    def run(self):
        """Inicia el cliente IoT y registra el handler de métodos directos"""
        self.client.on_method_request_received = self._method_request_handler
        logger.info("🚀 Esperando métodos directos de IoT Hub (Edge Module)...")
        try:
            self.client.connect()
            while True:
                pass  # Mantener el módulo corriendo
        except KeyboardInterrupt:
            logger.info("🛑 Deteniendo cliente...")
            self.client.shutdown()
