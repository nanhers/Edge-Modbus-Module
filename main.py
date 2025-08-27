import logging
from azure.iot.device import IoTHubModuleClient, MethodResponse
from commands import CommandService
from modbus_handler import ModbusHandler

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
)
logger = logging.getLogger(__name__)

# Crear instancia Modbus
modbus = ModbusHandler("192.168.100.7", 5020)

# Conectar Modbus
connected, msg = modbus.connect()
if not connected:
    logger.error("No se pudo conectar al esclavo Modbus: %s", msg)
    modbus.close()
    exit(1)
logger.info("Conexión Modbus exitosa")

# Crear servicio de comandos
service = CommandService(modbus)

# Crear cliente IoT Edge
client = IoTHubModuleClient.create_from_edge_environment()

def method_request_handler(method_request):
    logger.info("➡️ Recibido método directo: %s", method_request.name)
    
    if method_request.name == "reiniciar":
        # Pasar payload aunque no se use
        payload, status = service.reiniciar(method_request.payload)
        logger.info("✅ Resultado de reiniciar: %s, status: %s", payload, status)
    else:
        payload, status = {"mensaje": "Método no soportado"}, 404
        logger.warning("⚠️ Método no soportado: %s", method_request.name)

    response = MethodResponse.create_from_method_request(
        method_request, status, payload
    )
    try:
        client.send_method_response(response)
        logger.info("📤 Respuesta enviada correctamente para %s", method_request.name)
    except Exception as e:
        logger.error("❌ Error enviando respuesta: %s", e)

# Registrar handler
client.on_method_request_received = method_request_handler

logger.info("🚀 Cliente IoT Edge iniciado, esperando métodos directos...")
try:
    client.connect()
    while True:
        pass  # Mantener el módulo corriendo
except KeyboardInterrupt:
    logger.info("🛑 Deteniendo cliente...")
finally:
    client.shutdown()
    modbus.close()
    logger.info("✅ Cliente detenido y conexión Modbus cerrada")
