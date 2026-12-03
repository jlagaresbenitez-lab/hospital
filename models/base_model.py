from models.database import DatabaseConnection


class BaseModel:
    def __init__(self, db: DatabaseConnection | None = None):
        self.db = db or DatabaseConnection()

    def _listar(self, sp_nombre: str):
        return self.db.ejecutar_sp(sp_nombre)

    def _obtener_por_id(self, sp_nombre: str, id_valor):
        filas = self.db.ejecutar_sp(sp_nombre, (id_valor,))
        if isinstance(filas, list) and filas:
            return filas[0]
        return None

    def _eliminar(self, sp_nombre: str, id_valor):
        return self.db.ejecutar_sp(sp_nombre, (id_valor,))