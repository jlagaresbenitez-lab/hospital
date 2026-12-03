import inspect
from models import modelos_7
from utils.exceptions import ErrorApp

try:
    from models.paciente import Paciente
except ModuleNotFoundError:
    try:
        from models.modelos_7 import Paciente
    except ImportError:
        Paciente = None


def _resolver_modelo_paciente():
    for attr_name in ("PacienteModelo", "PacienteModel", "ModeloPaciente"):
        if hasattr(modelos_7, attr_name):
            return getattr(modelos_7, attr_name)

    for _, obj in inspect.getmembers(modelos_7, inspect.isclass):
        if obj.__module__ == modelos_7.__name__ and "paciente" in obj.__name__.lower():
            return obj

    for _, obj in inspect.getmembers(modelos_7, inspect.isclass):
        if obj.__module__ == modelos_7.__name__:
            return obj

    raise ImportError("No se encontró una clase de modelo de paciente en models.modelos_7")


PacienteModelo = _resolver_modelo_paciente()


def _construir_paciente(
    nombre: str,
    documento: str,
    telefono: str = "",
    correo: str = "",
    estado: str = "Activo",
    id_paciente: int | None = None,
):
    if Paciente is not None:
        if id_paciente is None:
            return Paciente(nombre, documento, telefono, correo, estado)
        return Paciente(nombre, documento, telefono, correo, estado, id_paciente=id_paciente)
    data = {
        "nombre": nombre,
        "documento": documento,
        "telefono": telefono,
        "correo": correo,
        "estado": estado,
    }
    if id_paciente is not None:
        data["id_paciente"] = id_paciente
    return data


class PacienteController:
    """Controlador del módulo Pacientes (7 operaciones)."""

    def __init__(self):
        self.modelo = PacienteModelo()

    def listar(self):
        try:
            return True, self.modelo.listar(), "Pacientes listados."
        except ErrorApp as e:
            return False, [], str(e)

    def obtener(self, id_val: int):
        try:
            dato = self.modelo.obtener(id_val)
            return True, [dato] if dato else [], "Consulta por ID de paciente lista."
        except ErrorApp as e:
            return False, [], str(e)

    def buscar(self, texto: str):
        try:
            return True, self.modelo.buscar(texto), "Búsqueda de pacientes lista."
        except ErrorApp as e:
            return False, [], str(e)

    def insertar(self, nombre: str, documento: str, telefono: str = "", correo: str = "", estado: str = "Activo"):
        try:
            entidad = _construir_paciente(nombre, documento, telefono, correo, estado)
            nuevo_id = self.modelo.insertar(entidad)
            payload = entidad.to_dict() if hasattr(entidad, "to_dict") else entidad
            return True, [payload], f"Paciente creado con ID {nuevo_id}: {entidad}"
        except (ErrorApp, ValueError, TypeError) as e:
            return False, [], str(e)

    def actualizar(self, id_val: int, nombre: str, documento: str, telefono: str = "", correo: str = "", estado: str = "Activo"):
        try:
            entidad = _construir_paciente(nombre, documento, telefono, correo, estado, id_paciente=id_val)
            self.modelo.actualizar(entidad)
            payload = entidad.to_dict() if hasattr(entidad, "to_dict") else entidad
            return True, [payload], f"Paciente {id_val} actualizado: {entidad}"
        except (ErrorApp, ValueError, TypeError) as e:
            return False, [], str(e)

    def eliminar(self, id_val: int):
        try:
            self.modelo.eliminar(id_val)
            return True, [], f"Paciente {id_val} eliminado."
        except ErrorApp as e:
            return False, [], str(e)

    def contar(self):
        try:
            total = self.modelo.contar()
            return True, [{"total_pacientes": total}], f"Total de pacientes: {total}"
        except ErrorApp as e:
            return False, [], str(e)