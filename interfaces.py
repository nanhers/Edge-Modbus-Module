from abc import ABC, abstractmethod
from typing import Tuple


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
