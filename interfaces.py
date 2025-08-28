# interfaces.py
from abc import ABC, abstractmethod
from typing import Tuple, Any, Dict
from azure.iot.device.iothub import MethodRequest

# -------------------------
# Interfaz para Modbus
# -------------------------
class IModbusHandler(ABC):
    """Interfaz para un cliente Modbus"""

    @abstractmethod
    def write_register(self, address: int, value: int) -> bool:
        pass

    @abstractmethod
    def close(self) -> None:
        pass

    @abstractmethod
    def connect(self) -> Tuple[bool, str]:
        pass

# -------------------------
# Interfaz para CommandService
# -------------------------
class ICommandService(ABC):
    """Interfaz para un servicio de comandos"""

    @abstractmethod
    def reiniciar(self, payload: Any = None) -> Tuple[Dict[str, str], int]:
        pass


# -------------------------
# Interfaz para IoTClient
# -------------------------
class IIoTClient(ABC):
    """Interfaz para un cliente IoT Edge"""

    @abstractmethod
    def run(self) -> None:
        pass

    @abstractmethod
    def _method_request_handler(self, method_request: MethodRequest) -> None:
        pass
