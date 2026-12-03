import mysql.connector
from mysql.connector import Error
from config import Config
from utils.exceptions import BaseDatosError


class DatabaseConnection:

    def __init__(self):
        self._config = {
            "host": Config.DB_HOST,
            "port": Config.DB_PORT,
            "user": Config.DB_USER,
            "password": Config.DB_PASSWORD,
            "database": Config.DB_NAME,
        }

    def _conectar(self):
        try:
            return mysql.connector.connect(**self._config)

        except Error as exc:
            raise BaseDatosError(
                f"No se pudo conectar a MySQL: {exc}"
            ) from exc

    def conectar(self):
        return self._conectar()

    def ejecutar_sp(self, nombre_sp: str, parametros: tuple = ()):
        conexion = None
        cursor = None

        try:
            conexion = self._conectar()
            cursor = conexion.cursor(dictionary=True)

            cursor.callproc(nombre_sp, parametros)

            resultados = []

            for resultado in cursor.stored_results():
                resultados.extend(resultado.fetchall())

            conexion.commit()

            return resultados if resultados else cursor.rowcount

        except Error as exc:
            if conexion and conexion.is_connected():
                conexion.rollback()

            raise BaseDatosError(
                f"Error en el procedimiento {nombre_sp}: {exc}"
            ) from exc

        finally:
            if cursor:
                cursor.close()

            if conexion and conexion.is_connected():
                conexion.close()