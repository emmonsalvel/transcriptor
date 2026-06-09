from abc import ABC, abstractmethod
from pathlib import Path


class BaseConverter(ABC):
    """Interfaz común a todos los converters.

    Cada formato implementa `convert`, que recibe la ruta de un archivo y
    devuelve su contenido como Markdown (UTF-8). Ante archivos vacíos o
    corruptos debe lanzar `ConversionError`.
    """

    @abstractmethod
    def convert(self, path: Path) -> str:
        """Convierte el archivo en `path` a una cadena Markdown."""
        raise NotImplementedError
