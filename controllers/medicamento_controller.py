from models.modelos_7 import MedicamentoModelo
from utils.exceptions import ErrorApp

try:
    from models.medicamento import Medicamento
except ModuleNotFoundError:
    try:
        from models.modelos_7 import Medicamento
    except ImportError:
        Medicamento = None


def _construir_medicamento(
    nombre: str,
    presentacion: str,
    stock: int = 0,
    precio_unitario: float = 0.0,
    id_medicamento: int | None = None,
):
    if Medicamento is not None:
        if id_medicamento is None:
            return Medicamento(nombre, presentacion, stock, precio_unitario)
        return Medicamento(nombre, presentacion, stock, precio_unitario, id_medicamento=id_medicamento)
    data = {
        "nombre": nombre,
        "presentacion": presentacion,
        "stock": stock,
        "precio_unitario": precio_unitario,
    }
    if id_medicamento is not None:
        data["id_medicamento"] = id_medicamento
    return data


class MedicamentoController:
    """Controlador del módulo Medicamentos (7 operaciones)."""

    def __init__(self):
        self.modelo = MedicamentoModelo()

    def listar(self):
        try:
            return True, self.modelo.listar(), "Medicamentos listados."
        except ErrorApp as e:
            return False, [], str(e)

    def obtener(self, id_val: int):
        try:
            dato = self.modelo.obtener(id_val)
            return True, [dato] if dato else [], "Consulta por ID de medicamento lista."
        except ErrorApp as e:
            return False, [], str(e)

    def buscar(self, texto: str):
        try:
            return True, self.modelo.buscar(texto), "Búsqueda de medicamentos lista."
        except ErrorApp as e:
            return False, [], str(e)

    def insertar(self, nombre: str, presentacion: str, stock: int = 0, precio_unitario: float = 0.0):
        try:
            entidad = _construir_medicamento(nombre, presentacion, stock, precio_unitario)
            nuevo_id = self.modelo.insertar(entidad)
            payload = entidad.to_dict() if hasattr(entidad, "to_dict") else entidad
            return True, [payload], f"Medicamento creado con ID {nuevo_id}: {entidad}"
        except (ErrorApp, ValueError, TypeError) as e:
            return False, [], str(e)

    def actualizar(self, id_val: int, nombre: str, presentacion: str, stock: int = 0, precio_unitario: float = 0.0):
        try:
            entidad = _construir_medicamento(nombre, presentacion, stock, precio_unitario, id_medicamento=id_val)
            self.modelo.actualizar(entidad)
            payload = entidad.to_dict() if hasattr(entidad, "to_dict") else entidad
            return True, [payload], f"Medicamento {id_val} actualizado: {entidad}"
        except (ErrorApp, ValueError, TypeError) as e:
            return False, [], str(e)

    def eliminar(self, id_val: int):
        try:
            self.modelo.eliminar(id_val)
            return True, [], f"Medicamento {id_val} eliminado."
        except ErrorApp as e:
            return False, [], str(e)

    def contar(self):
        try:
            total = self.modelo.contar()
            return True, [{"total_medicamentos": total}], f"Total de medicamentos: {total}"
        except ErrorApp as e:
            return False, [], str(e)