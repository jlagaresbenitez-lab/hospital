from models.base_model import BaseModel
from utils.exceptions import ValidacionError


class Entidad:
    def __init__(self, id_item: int | None, nombre: str, activo: bool = True):
        if not nombre or not nombre.strip():
            raise ValidacionError("El nombre es obligatorio.")
        self.id_item = id_item
        self.nombre = nombre.strip()
        self.activo = bool(activo)


class EntidadModel(BaseModel):
    def listar(self):
        return self._listar("sp_listar_entidades")

    def obtener(self, id_item: int):
        return self._obtener_por_id("sp_obtener_entidad", id_item)

    def crear(self, entidad: Entidad):
        return self.db.ejecutar_sp(
            "sp_crear_entidad",
            (entidad.nombre, entidad.activo),
        )

    def actualizar(self, entidad: Entidad):
        if entidad.id_item is None:
            raise ValidacionError("Falta el ID para actualizar.")
        return self.db.ejecutar_sp(
            "sp_actualizar_entidad",
            (entidad.id_item, entidad.nombre, entidad.activo),
        )

    def eliminar(self, id_item: int):
        return self._eliminar("sp_eliminar_entidad", id_item)