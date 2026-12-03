from models.modelos_7 import ConsultorioModelo
from utils.exceptions import ErrorApp

try:
    from models.consultorio import Consultorio
except ModuleNotFoundError:
    try:
        from models.modelos_7 import Consultorio
    except ImportError:
        Consultorio = None


def _construir_consultorio(
    numero: str,
    piso: int,
    especialidad: str,
    estado: str = "Disponible",
    id_consultorio: int | None = None,
):
    if Consultorio is not None:
        if id_consultorio is None:
            return Consultorio(numero, piso, especialidad, estado)
        return Consultorio(numero, piso, especialidad, estado, id_consultorio=id_consultorio)
    data = {
        "numero": numero,
        "piso": piso,
        "especialidad": especialidad,
        "estado": estado,
    }
    if id_consultorio is not None:
        data["id_consultorio"] = id_consultorio
    return data


class ConsultorioController:
    """Controlador del módulo Consultorios (7 operaciones)."""

    def __init__(self):
        self.modelo = ConsultorioModelo()

    def listar(self):
        try:
            return True, self.modelo.listar(), "Consultorios listados."
        except ErrorApp as e:
            return False, [], str(e)

    def obtener(self, id_val: int):
        try:
            dato = self.modelo.obtener(id_val)
            return True, [dato] if dato else [], "Consulta por ID de consultorio lista."
        except ErrorApp as e:
            return False, [], str(e)

    def buscar(self, texto: str):
        try:
            return True, self.modelo.buscar(texto), "Búsqueda de consultorios lista."
        except ErrorApp as e:
            return False, [], str(e)

    def insertar(self, numero: str, piso: int, especialidad: str, estado: str = "Disponible"):
        try:
            entidad = _construir_consultorio(numero, piso, especialidad, estado)
            nuevo_id = self.modelo.insertar(entidad)
            payload = entidad.to_dict() if hasattr(entidad, "to_dict") else entidad
            return True, [payload], f"Consultorio creado con ID {nuevo_id}: {entidad}"
        except (ErrorApp, ValueError, TypeError) as e:
            return False, [], str(e)

    def actualizar(self, id_val: int, numero: str, piso: int, especialidad: str, estado: str = "Disponible"):
        try:
            entidad = _construir_consultorio(numero, piso, especialidad, estado, id_consultorio=id_val)
            self.modelo.actualizar(entidad)
            payload = entidad.to_dict() if hasattr(entidad, "to_dict") else entidad
            return True, [payload], f"Consultorio {id_val} actualizado: {entidad}"
        except (ErrorApp, ValueError, TypeError) as e:
            return False, [], str(e)

    def eliminar(self, id_val: int):
        try:
            self.modelo.eliminar(id_val)
            return True, [], f"Consultorio {id_val} eliminado."
        except ErrorApp as e:
            return False, [], str(e)

    def contar(self):
        try:
            total = self.modelo.contar()
            return True, [{"total_consultorios": total}], f"Total de consultorios: {total}"
        except ErrorApp as e:
            return False, [], str(e)