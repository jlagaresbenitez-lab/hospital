from models.modelo_entidad import Entidad, EntidadModel
from utils.exceptions import ValidacionError, BaseDatosError


class EntidadController:

    def __init__(self, modelo: EntidadModel | None = None):
        self.modelo = modelo or EntidadModel()

    def _a_entero(self, valor):
        try:
            return int(valor)
        except (TypeError, ValueError) as exc:
            raise ValidacionError("El ID debe ser un número entero.") from exc

    def listar_entidades(self):
        try:
            datos = self.modelo.listar()
            return True, datos
        except (ValidacionError, BaseDatosError) as exc:
            return False, str(exc)

    def buscar_entidad(self, id_item):
        try:
            id_entero = self._a_entero(id_item)
            datos = self.modelo.obtener(id_entero)

            if datos is None:
                return False, "No se encontro la entidad."

            return True, datos
        except (ValidacionError, BaseDatosError) as exc:
            return False, str(exc)

    def crear_entidad(self, nombre, activo=True):
        try:
            entidad = Entidad(None, nombre, activo)
            resultado = self.modelo.crear(entidad)
            return True, resultado
        except (ValidacionError, BaseDatosError) as exc:
            return False, str(exc)

    def actualizar_entidad(self, id_item, nombre, activo=True):
        try:
            id_entero = self._a_entero(id_item)
            entidad = Entidad(id_entero, nombre, activo)
            resultado = self.modelo.actualizar(entidad)
            return True, resultado
        except (ValidacionError, BaseDatosError) as exc:
            return False, str(exc)

    def eliminar_entidad(self, id_item):
        try:
            id_entero = self._a_entero(id_item)
            resultado = self.modelo.eliminar(id_entero)
            return True, resultado
        except (ValidacionError, BaseDatosError) as exc:
            return False, str(exc)