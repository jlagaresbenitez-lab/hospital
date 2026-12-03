from models.modelo_entidad import Entidad, EntidadModel
from utils.exceptions import BaseDatosError, ValidacionError


class EntidadController:
    def __init__(self, modelo: EntidadModel | None = None):
        self.modelo = modelo or EntidadModel()

    def listar_entidades(self):
        try:
            return True, self.modelo.listar()
        except BaseDatosError as exc:
            return False, str(exc)

    def obtener_entidad(self, id_item: int):
        try:
            return True, self.modelo.obtener(id_item)
        except BaseDatosError as exc:
            return False, str(exc)

    def crear_entidad(self, nombre: str, activo: bool = True):
        try:
            entidad = Entidad(id_item=None, nombre=nombre, activo=activo)
            resultado = self.modelo.crear(entidad)
            return True, resultado
        except (ValidacionError, BaseDatosError) as exc:
            return False, str(exc)

    def actualizar_entidad(self, id_item: int, nombre: str, activo: bool = True):
        try:
            entidad = Entidad(id_item=id_item, nombre=nombre, activo=activo)
            resultado = self.modelo.actualizar(entidad)
            return True, resultado
        except (ValidacionError, BaseDatosError) as exc:
            return False, str(exc)

    def eliminar_entidad(self, id_item: int):
        try:
            resultado = self.modelo.eliminar(id_item)
            return True, resultado
        except BaseDatosError as exc:
            return False, str(exc)