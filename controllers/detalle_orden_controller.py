from models.modelos_7 import DetalleOrdenModelo
from utils.exceptions import ErrorApp

try:
    from models.detalle_orden import DetalleOrden
except ModuleNotFoundError:
    try:
        from models.modelos_7 import DetalleOrden
    except ImportError:
        DetalleOrden = None


def _construir_detalle_orden(
    id_orden: int,
    id_servicio: int,
    cantidad: int = 1,
    observacion: str = "",
    id_detalle_orden: int | None = None,
):
    if DetalleOrden is not None:
        if id_detalle_orden is None:
            return DetalleOrden(id_orden, id_servicio, cantidad, observacion)
        return DetalleOrden(id_orden, id_servicio, cantidad, observacion, id_detalle_orden=id_detalle_orden)
    data = {
        "id_orden": id_orden,
        "id_servicio": id_servicio,
        "cantidad": cantidad,
        "observacion": observacion,
    }
    if id_detalle_orden is not None:
        data["id_detalle_orden"] = id_detalle_orden
    return data


class DetalleOrdenController:
    """Controlador del módulo DetalleOrden (7 operaciones)."""

    def __init__(self):
        self.modelo = DetalleOrdenModelo()

    def listar(self):
        try:
            return True, self.modelo.listar(), "Detalles de orden listados."
        except ErrorApp as e:
            return False, [], str(e)

    def obtener(self, id_val: int):
        try:
            dato = self.modelo.obtener(id_val)
            return True, [dato] if dato else [], "Consulta por ID de detalle de orden lista."
        except ErrorApp as e:
            return False, [], str(e)

    def buscar(self, texto: str):
        try:
            return True, self.modelo.buscar(texto), "Búsqueda de detalles de orden lista."
        except ErrorApp as e:
            return False, [], str(e)

    def insertar(self, id_orden: int, id_servicio: int, cantidad: int = 1, observacion: str = ""):
        try:
            entidad = _construir_detalle_orden(id_orden, id_servicio, cantidad, observacion)
            nuevo_id = self.modelo.insertar(entidad)
            payload = entidad.to_dict() if hasattr(entidad, "to_dict") else entidad
            return True, [payload], f"Detalle de orden creado con ID {nuevo_id}: {entidad}"
        except (ErrorApp, ValueError, TypeError) as e:
            return False, [], str(e)

    def actualizar(self, id_val: int, id_orden: int, id_servicio: int, cantidad: int = 1, observacion: str = ""):
        try:
            entidad = _construir_detalle_orden(id_orden, id_servicio, cantidad, observacion, id_detalle_orden=id_val)
            self.modelo.actualizar(entidad)
            payload = entidad.to_dict() if hasattr(entidad, "to_dict") else entidad
            return True, [payload], f"Detalle de orden {id_val} actualizado: {entidad}"
        except (ErrorApp, ValueError, TypeError) as e:
            return False, [], str(e)

    def eliminar(self, id_val: int):
        try:
            self.modelo.eliminar(id_val)
            return True, [], f"Detalle de orden {id_val} eliminado."
        except ErrorApp as e:
            return False, [], str(e)

    def contar(self):
        try:
            total = self.modelo.contar()
            return True, [{"total_detalles_orden": total}], f"Total de detalles de orden: {total}"
        except ErrorApp as e:
            return False, [], str(e)