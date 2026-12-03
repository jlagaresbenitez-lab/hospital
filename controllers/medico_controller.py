from models.modelos_7 import MedicoModelo
from utils.exceptions import ErrorApp

try:
    from models.medico import Medico
except ModuleNotFoundError:
    try:
        from models.modelos_7 import Medico
    except ImportError:
        Medico = None


def _construir_medico(
    nombre: str,
    especialidad: str,
    registro_medico: str = "",
    telefono: str = "",
    estado: str = "Activo",
    id_medico: int | None = None,
):
    if Medico is not None:
        if id_medico is None:
            return Medico(nombre, especialidad, registro_medico, telefono, estado)
        return Medico(
            nombre,
            especialidad,
            registro_medico,
            telefono,
            estado,
            id_medico=id_medico,
        )
    data = {
        "nombre": nombre,
        "especialidad": especialidad,
        "registro_medico": registro_medico,
        "telefono": telefono,
        "estado": estado,
    }
    if id_medico is not None:
        data["id_medico"] = id_medico
    return data


class MedicoController:
    """Controlador del módulo Médicos (7 operaciones)."""

    def __init__(self):
        self.modelo = MedicoModelo()

    def listar(self):
        try:
            return True, self.modelo.listar(), "Médicos listados."
        except ErrorApp as e:
            return False, [], str(e)

    def obtener(self, id_val: int):
        try:
            dato = self.modelo.obtener(id_val)
            return True, [dato] if dato else [], "Consulta por ID de médico lista."
        except ErrorApp as e:
            return False, [], str(e)

    def buscar(self, texto: str):
        try:
            return True, self.modelo.buscar(texto), "Búsqueda de médicos lista."
        except ErrorApp as e:
            return False, [], str(e)

    def insertar(
        self,
        nombre: str,
        especialidad: str,
        registro_medico: str = "",
        telefono: str = "",
        estado: str = "Activo",
    ):
        try:
            entidad = _construir_medico(
                nombre,
                especialidad,
                registro_medico,
                telefono,
                estado,
            )
            nuevo_id = self.modelo.insertar(entidad)
            payload = entidad.to_dict() if hasattr(entidad, "to_dict") else entidad
            return True, [payload], f"Médico creado con ID {nuevo_id}: {entidad}"
        except (ErrorApp, ValueError, TypeError) as e:
            return False, [], str(e)

    def actualizar(
        self,
        id_val: int,
        nombre: str,
        especialidad: str,
        registro_medico: str = "",
        telefono: str = "",
        estado: str = "Activo",
    ):
        try:
            entidad = _construir_medico(
                nombre,
                especialidad,
                registro_medico,
                telefono,
                estado,
                id_medico=id_val,
            )
            self.modelo.actualizar(entidad)
            payload = entidad.to_dict() if hasattr(entidad, "to_dict") else entidad
            return True, [payload], f"Médico {id_val} actualizado: {entidad}"
        except (ErrorApp, ValueError, TypeError) as e:
            return False, [], str(e)

    def eliminar(self, id_val: int):
        try:
            self.modelo.eliminar(id_val)
            return True, [], f"Médico {id_val} eliminado."
        except ErrorApp as e:
            return False, [], str(e)

    def contar(self):
        try:
            total = self.modelo.contar()
            return True, [{"total_medicos": total}], f"Total de médicos: {total}"
        except ErrorApp as e:
            return False, [], str(e)