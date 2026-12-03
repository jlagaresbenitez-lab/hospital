from models.modelos_7 import OrdenModelo
from utils.exceptions import ErrorApp

try:
    from models.orden import Orden
except ModuleNotFoundError:
    try:
        from models.modelos_7 import Orden
    except ImportError:
        Orden = None


def _construir_orden(
    id_paciente: int,
    id_medico: int,
    tipo_orden: str = "Médica",
    estado: str = "Pendiente",
    observacion: str = "",
    id_orden: int | None = None,
):
    if Orden is not None:
        if id_orden is None:
            return Orden(id_paciente, id_medico, tipo_orden, estado, observacion)
        return Orden(
            id_paciente,
            id_medico,
            tipo_orden,
            estado,
            observacion,
            id_orden=id_orden,
        )
    data = {
        "id_paciente": id_paciente,
        "id_medico": id_medico,
        "tipo_orden": tipo_orden,
        "estado": estado,
        "observacion": observacion,
    }
    if id_orden is not None:
        data["id_orden"] = id_orden
    return data


class OrdenController:
    """Controlador del módulo Órdenes (7 operaciones)."""

    def __init__(self):
        self.modelo = OrdenModelo()

    def listar(self):
        try:
            return True, self.modelo.listar(), "Órdenes listadas."
        except ErrorApp as e:
            return False, [], str(e)

    def obtener(self, id_val: int):
        try:
            dato = self.modelo.obtener(id_val)
            return True, [dato] if dato else [], "Consulta por ID de orden lista."
        except ErrorApp as e:
            return False, [], str(e)

    def buscar(self, texto: str):
        try:
            return True, self.modelo.buscar(texto), "Búsqueda de órdenes lista."
        except ErrorApp as e:
            return False, [], str(e)

    def insertar(
        self,
        id_paciente: int,
        id_medico: int,
        tipo_orden: str = "Médica",
        estado: str = "Pendiente",
        observacion: str = "",
    ):
        try:
            entidad = _construir_orden(
                id_paciente,
                id_medico,
                tipo_orden,
                estado,
                observacion,
            )
            nuevo_id = self.modelo.insertar(entidad)
            payload = entidad.to_dict() if hasattr(entidad, "to_dict") else entidad
            return True, [payload], f"Orden creada con ID {nuevo_id}: {entidad}"
        except (ErrorApp, ValueError, TypeError) as e:
            return False, [], str(e)

    def actualizar(
        self,
        id_val: int,
        id_paciente: int,
        id_medico: int,
        tipo_orden: str = "Médica",
        estado: str = "Pendiente",
        observacion: str = "",
    ):
        try:
            entidad = _construir_orden(
                id_paciente,
                id_medico,
                tipo_orden,
                estado,
                observacion,
                id_orden=id_val,
            )
            self.modelo.actualizar(entidad)
            payload = entidad.to_dict() if hasattr(entidad, "to_dict") else entidad
            return True, [payload], f"Orden {id_val} actualizada: {entidad}"
        except (ErrorApp, ValueError, TypeError) as e:
            return False, [], str(e)

    def eliminar(self, id_val: int):
        try:
            self.modelo.eliminar(id_val)
            return True, [], f"Orden {id_val} eliminada."
        except ErrorApp as e:
            return False, [], str(e)

    def contar(self):
        try:
            total = self.modelo.contar()
            return True, [{"total_ordenes": total}], f"Total de órdenes: {total}"
        except ErrorApp as e:
            return False, [], str(e)