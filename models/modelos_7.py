
import mysql.connector
from mysql.connector import Error

from config import Config
from utils.exceptions import ErrorApp


class CitaModelo:

    def _conectar(self):
        try:
            return mysql.connector.connect(
                host=Config.DB_HOST,
                port=Config.DB_PORT,
                user=Config.DB_USER,
                password=Config.DB_PASSWORD,
                database=Config.DB_NAME
            )
        except Error as e:
            raise ErrorApp(f"Error de conexión: {e}")

    def listar(self):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor(dictionary=True)
            cursor.execute("SELECT * FROM citas")
            return cursor.fetchall()
        except Error as e:
            raise ErrorApp(f"Error al listar citas: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def obtener(self, id_val):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor(dictionary=True)
            cursor.execute(
                "SELECT * FROM citas WHERE id_cita = %s",
                (id_val,)
            )
            return cursor.fetchone()
        except Error as e:
            raise ErrorApp(f"Error al obtener cita: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def buscar(self, texto):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor(dictionary=True)
            valor = f"%{texto}%"
            cursor.execute(
                """
                SELECT * FROM citas
                WHERE CAST(id_cita AS CHAR) LIKE %s
                OR motivo LIKE %s
                """,
                (valor, valor)
            )
            return cursor.fetchall()
        except Error as e:
            raise ErrorApp(f"Error al buscar citas: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def insertar(self, entidad):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor()
            datos = entidad if isinstance(entidad, dict) else entidad.to_dict()

            cursor.execute(
                """
                INSERT INTO citas
                (id_paciente, id_medico, id_consultorio, motivo)
                VALUES (%s, %s, %s, %s)
                """,
                (
                    datos["id_paciente"],
                    datos["id_medico"],
                    datos["id_consultorio"],
                    datos["motivo"]
                )
            )
            conexion.commit()
            return cursor.lastrowid
        except Error as e:
            if conexion:
                conexion.rollback()
            raise ErrorApp(f"Error al insertar cita: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def actualizar(self, entidad):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor()
            datos = entidad if isinstance(entidad, dict) else entidad.to_dict()

            cursor.execute(
                """
                UPDATE citas
                SET id_paciente = %s,
                    id_medico = %s,
                    id_consultorio = %s,
                    motivo = %s
                WHERE id_cita = %s
                """,
                (
                    datos["id_paciente"],
                    datos["id_medico"],
                    datos["id_consultorio"],
                    datos["motivo"],
                    datos["id_cita"]
                )
            )
            conexion.commit()
            return True
        except Error as e:
            if conexion:
                conexion.rollback()
            raise ErrorApp(f"Error al actualizar cita: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def eliminar(self, id_val):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor()
            cursor.execute(
                "DELETE FROM citas WHERE id_cita = %s",
                (id_val,)
            )
            conexion.commit()
            return True
        except Error as e:
            if conexion:
                conexion.rollback()
            raise ErrorApp(f"Error al eliminar cita: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def contar(self):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor()
            cursor.execute("SELECT COUNT(*) FROM citas")
            return cursor.fetchone()[0]
        except Error as e:
            raise ErrorApp(f"Error al contar citas: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()


class ConsultorioModelo:

    def _conectar(self):
        try:
            return mysql.connector.connect(
                host=Config.DB_HOST,
                port=Config.DB_PORT,
                user=Config.DB_USER,
                password=Config.DB_PASSWORD,
                database=Config.DB_NAME
            )
        except Error as e:
            raise ErrorApp(f"Error de conexión: {e}")

    def listar(self):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor(dictionary=True)
            cursor.execute("SELECT * FROM consultorios")
            return cursor.fetchall()
        except Error as e:
            raise ErrorApp(f"Error al listar consultorios: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def obtener(self, id_val):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor(dictionary=True)
            cursor.execute(
                "SELECT * FROM consultorios WHERE id_consultorio = %s",
                (id_val,)
            )
            return cursor.fetchone()
        except Error as e:
            raise ErrorApp(f"Error al obtener consultorio: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def buscar(self, texto):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor(dictionary=True)
            valor = f"%{texto}%"
            cursor.execute(
                """
                SELECT * FROM consultorios
                WHERE CAST(id_consultorio AS CHAR) LIKE %s
                OR numero LIKE %s
                OR especialidad LIKE %s
                """,
                (valor, valor, valor)
            )
            return cursor.fetchall()
        except Error as e:
            raise ErrorApp(f"Error al buscar consultorios: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def insertar(self, entidad):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor()
            datos = entidad if isinstance(entidad, dict) else entidad.to_dict()

            cursor.execute(
                """
                INSERT INTO consultorios
                (numero, piso, especialidad, estado)
                VALUES (%s, %s, %s, %s)
                """,
                (
                    datos["numero"],
                    datos["piso"],
                    datos["especialidad"],
                    datos["estado"]
                )
            )
            conexion.commit()
            return cursor.lastrowid
        except Error as e:
            if conexion:
                conexion.rollback()
            raise ErrorApp(f"Error al insertar consultorio: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def actualizar(self, entidad):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor()
            datos = entidad if isinstance(entidad, dict) else entidad.to_dict()

            cursor.execute(
                """
                UPDATE consultorios
                SET numero = %s,
                    piso = %s,
                    especialidad = %s,
                    estado = %s
                WHERE id_consultorio = %s
                """,
                (
                    datos["numero"],
                    datos["piso"],
                    datos["especialidad"],
                    datos["estado"],
                    datos["id_consultorio"]
                )
            )
            conexion.commit()
            return True
        except Error as e:
            if conexion:
                conexion.rollback()
            raise ErrorApp(f"Error al actualizar consultorio: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def eliminar(self, id_val):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor()
            cursor.execute(
                "DELETE FROM consultorios WHERE id_consultorio = %s",
                (id_val,)
            )
            conexion.commit()
            return True
        except Error as e:
            if conexion:
                conexion.rollback()
            raise ErrorApp(f"Error al eliminar consultorio: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def contar(self):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor()
            cursor.execute("SELECT COUNT(*) FROM consultorios")
            return cursor.fetchone()[0]
        except Error as e:
            raise ErrorApp(f"Error al contar consultorios: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()


class DetalleOrdenModelo:

    def _conectar(self):
        try:
            return mysql.connector.connect(
                host=Config.DB_HOST,
                port=Config.DB_PORT,
                user=Config.DB_USER,
                password=Config.DB_PASSWORD,
                database=Config.DB_NAME
            )
        except Error as e:
            raise ErrorApp(f"Error de conexión: {e}")

    def listar(self):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor(dictionary=True)
            cursor.execute("SELECT * FROM detalle_orden")
            return cursor.fetchall()
        except Error as e:
            raise ErrorApp(f"Error al listar detalles: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def obtener(self, id_val):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor(dictionary=True)
            cursor.execute(
                "SELECT * FROM detalle_orden WHERE id_detalle_orden = %s",
                (id_val,)
            )
            return cursor.fetchone()
        except Error as e:
            raise ErrorApp(f"Error al obtener detalle: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def buscar(self, texto):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor(dictionary=True)
            valor = f"%{texto}%"
            cursor.execute(
                """
                SELECT * FROM detalle_orden
                WHERE CAST(id_detalle_orden AS CHAR) LIKE %s
                OR CAST(id_orden AS CHAR) LIKE %s
                OR CAST(id_servicio AS CHAR) LIKE %s
                OR observacion LIKE %s
                """,
                (valor, valor, valor, valor)
            )
            return cursor.fetchall()
        except Error as e:
            raise ErrorApp(f"Error al buscar detalles: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def insertar(self, entidad):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor()
            datos = entidad if isinstance(entidad, dict) else entidad.to_dict()

            cursor.execute(
                """
                INSERT INTO detalle_orden
                (id_orden, id_servicio, cantidad, observacion)
                VALUES (%s, %s, %s, %s)
                """,
                (
                    datos["id_orden"],
                    datos["id_servicio"],
                    datos["cantidad"],
                    datos["observacion"]
                )
            )
            conexion.commit()
            return cursor.lastrowid
        except Error as e:
            if conexion:
                conexion.rollback()
            raise ErrorApp(f"Error al insertar detalle: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def actualizar(self, entidad):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor()
            datos = entidad if isinstance(entidad, dict) else entidad.to_dict()

            cursor.execute(
                """
                UPDATE detalle_orden
                SET id_orden = %s,
                    id_servicio = %s,
                    cantidad = %s,
                    observacion = %s
                WHERE id_detalle_orden = %s
                """,
                (
                    datos["id_orden"],
                    datos["id_servicio"],
                    datos["cantidad"],
                    datos["observacion"],
                    datos["id_detalle_orden"]
                )
            )
            conexion.commit()
            return True
        except Error as e:
            if conexion:
                conexion.rollback()
            raise ErrorApp(f"Error al actualizar detalle: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def eliminar(self, id_val):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor()
            cursor.execute(
                "DELETE FROM detalle_orden WHERE id_detalle_orden = %s",
                (id_val,)
            )
            conexion.commit()
            return True
        except Error as e:
            if conexion:
                conexion.rollback()
            raise ErrorApp(f"Error al eliminar detalle: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def contar(self):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor()
            cursor.execute("SELECT COUNT(*) FROM detalle_orden")
            return cursor.fetchone()[0]
        except Error as e:
            raise ErrorApp(f"Error al contar detalles: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()


class MedicamentoModelo:

    def _conectar(self):
        try:
            return mysql.connector.connect(
                host=Config.DB_HOST,
                port=Config.DB_PORT,
                user=Config.DB_USER,
                password=Config.DB_PASSWORD,
                database=Config.DB_NAME
            )
        except Error as e:
            raise ErrorApp(f"Error de conexión: {e}")

    def listar(self):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor(dictionary=True)
            cursor.execute("SELECT * FROM medicamentos")
            return cursor.fetchall()
        except Error as e:
            raise ErrorApp(f"Error al listar medicamentos: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def obtener(self, id_val):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor(dictionary=True)
            cursor.execute(
                "SELECT * FROM medicamentos WHERE id_medicamento = %s",
                (id_val,)
            )
            return cursor.fetchone()
        except Error as e:
            raise ErrorApp(f"Error al obtener medicamento: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def buscar(self, texto):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor(dictionary=True)
            valor = f"%{texto}%"
            cursor.execute(
                """
                SELECT * FROM medicamentos
                WHERE CAST(id_medicamento AS CHAR) LIKE %s
                OR nombre LIKE %s
                OR presentacion LIKE %s
                """,
                (valor, valor, valor)
            )
            return cursor.fetchall()
        except Error as e:
            raise ErrorApp(f"Error al buscar medicamentos: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def insertar(self, entidad):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor()
            datos = entidad if isinstance(entidad, dict) else entidad.to_dict()

            cursor.execute(
                """
                INSERT INTO medicamentos
                (nombre, presentacion, stock, precio_unitario)
                VALUES (%s, %s, %s, %s)
                """,
                (
                    datos["nombre"],
                    datos["presentacion"],
                    datos["stock"],
                    datos["precio_unitario"]
                )
            )
            conexion.commit()
            return cursor.lastrowid
        except Error as e:
            if conexion:
                conexion.rollback()
            raise ErrorApp(f"Error al insertar medicamento: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def actualizar(self, entidad):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor()
            datos = entidad if isinstance(entidad, dict) else entidad.to_dict()

            cursor.execute(
                """
                UPDATE medicamentos
                SET nombre = %s,
                    presentacion = %s,
                    stock = %s,
                    precio_unitario = %s
                WHERE id_medicamento = %s
                """,
                (
                    datos["nombre"],
                    datos["presentacion"],
                    datos["stock"],
                    datos["precio_unitario"],
                    datos["id_medicamento"]
                )
            )
            conexion.commit()
            return True
        except Error as e:
            if conexion:
                conexion.rollback()
            raise ErrorApp(f"Error al actualizar medicamento: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def eliminar(self, id_val):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor()
            cursor.execute(
                "DELETE FROM medicamentos WHERE id_medicamento = %s",
                (id_val,)
            )
            conexion.commit()
            return True
        except Error as e:
            if conexion:
                conexion.rollback()
            raise ErrorApp(f"Error al eliminar medicamento: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def contar(self):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor()
            cursor.execute("SELECT COUNT(*) FROM medicamentos")
            return cursor.fetchone()[0]
        except Error as e:
            raise ErrorApp(f"Error al contar medicamentos: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

class MedicoModelo:

    def _conectar(self):
        try:
            return mysql.connector.connect(
                host=Config.DB_HOST,
                port=Config.DB_PORT,
                user=Config.DB_USER,
                password=Config.DB_PASSWORD,
                database=Config.DB_NAME
            )
        except Error as e:
            raise ErrorApp(f"Error de conexión: {e}")

    def listar(self):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor(dictionary=True)
            cursor.execute("SELECT * FROM medicos")
            return cursor.fetchall()
        except Error as e:
            raise ErrorApp(f"Error al listar médicos: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def obtener(self, id_val):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor(dictionary=True)
            cursor.execute(
                "SELECT * FROM medicos WHERE id_medico = %s",
                (id_val,)
            )
            return cursor.fetchone()
        except Error as e:
            raise ErrorApp(f"Error al obtener médico: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def buscar(self, texto):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor(dictionary=True)
            valor = f"%{texto}%"
            cursor.execute(
                """
                SELECT * FROM medicos
                WHERE CAST(id_medico AS CHAR) LIKE %s
                OR nombre LIKE %s
                OR especialidad LIKE %s
                OR registro_medico LIKE %s
                OR telefono LIKE %s
                """,
                (valor, valor, valor, valor, valor)
            )
            return cursor.fetchall()
        except Error as e:
            raise ErrorApp(f"Error al buscar médicos: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def insertar(self, entidad):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor()
            datos = entidad if isinstance(entidad, dict) else entidad.to_dict()

            cursor.execute(
                """
                INSERT INTO medicos
                (nombre, especialidad, registro_medico, telefono, estado)
                VALUES (%s, %s, %s, %s, %s)
                """,
                (
                    datos["nombre"],
                    datos["especialidad"],
                    datos["registro_medico"],
                    datos["telefono"],
                    datos["estado"]
                )
            )
            conexion.commit()
            return cursor.lastrowid
        except Error as e:
            if conexion:
                conexion.rollback()
            raise ErrorApp(f"Error al insertar médico: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def actualizar(self, entidad):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor()
            datos = entidad if isinstance(entidad, dict) else entidad.to_dict()

            cursor.execute(
                """
                UPDATE medicos
                SET nombre = %s,
                    especialidad = %s,
                    registro_medico = %s,
                    telefono = %s,
                    estado = %s
                WHERE id_medico = %s
                """,
                (
                    datos["nombre"],
                    datos["especialidad"],
                    datos["registro_medico"],
                    datos["telefono"],
                    datos["estado"],
                    datos["id_medico"]
                )
            )
            conexion.commit()
            return True
        except Error as e:
            if conexion:
                conexion.rollback()
            raise ErrorApp(f"Error al actualizar médico: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def eliminar(self, id_val):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor()
            cursor.execute(
                "DELETE FROM medicos WHERE id_medico = %s",
                (id_val,)
            )
            conexion.commit()
            return True
        except Error as e:
            if conexion:
                conexion.rollback()
            raise ErrorApp(f"Error al eliminar médico: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def contar(self):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor()
            cursor.execute("SELECT COUNT(*) FROM medicos")
            return cursor.fetchone()[0]
        except Error as e:
            raise ErrorApp(f"Error al contar médicos: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

class OrdenModelo:

    def _conectar(self):
        try:
            return mysql.connector.connect(
                host=Config.DB_HOST,
                port=Config.DB_PORT,
                user=Config.DB_USER,
                password=Config.DB_PASSWORD,
                database=Config.DB_NAME
            )
        except Error as e:
            raise ErrorApp(f"Error de conexión: {e}")

    def listar(self):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor(dictionary=True)
            cursor.execute("SELECT * FROM ordenes")
            return cursor.fetchall()
        except Error as e:
            raise ErrorApp(f"Error al listar órdenes: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def obtener(self, id_val):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor(dictionary=True)
            cursor.execute(
                "SELECT * FROM ordenes WHERE id_orden = %s",
                (id_val,)
            )
            return cursor.fetchone()
        except Error as e:
            raise ErrorApp(f"Error al obtener orden: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def buscar(self, texto):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor(dictionary=True)
            valor = f"%{texto}%"
            cursor.execute(
                """
                SELECT * FROM ordenes
                WHERE CAST(id_orden AS CHAR) LIKE %s
                OR CAST(id_paciente AS CHAR) LIKE %s
                OR CAST(id_medico AS CHAR) LIKE %s
                OR tipo_orden LIKE %s
                OR estado LIKE %s
                OR observacion LIKE %s
                """,
                (valor, valor, valor, valor, valor, valor)
            )
            return cursor.fetchall()
        except Error as e:
            raise ErrorApp(f"Error al buscar órdenes: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def insertar(self, entidad):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor()
            datos = entidad if isinstance(entidad, dict) else entidad.to_dict()

            cursor.execute(
                """
                INSERT INTO ordenes
                (id_paciente, id_medico, tipo_orden, estado, observacion)
                VALUES (%s, %s, %s, %s, %s)
                """,
                (
                    datos["id_paciente"],
                    datos["id_medico"],
                    datos["tipo_orden"],
                    datos["estado"],
                    datos["observacion"]
                )
            )
            conexion.commit()
            return cursor.lastrowid
        except Error as e:
            if conexion:
                conexion.rollback()
            raise ErrorApp(f"Error al insertar orden: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def actualizar(self, entidad):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor()
            datos = entidad if isinstance(entidad, dict) else entidad.to_dict()

            cursor.execute(
                """
                UPDATE ordenes
                SET id_paciente = %s,
                    id_medico = %s,
                    tipo_orden = %s,
                    estado = %s,
                    observacion = %s
                WHERE id_orden = %s
                """,
                (
                    datos["id_paciente"],
                    datos["id_medico"],
                    datos["tipo_orden"],
                    datos["estado"],
                    datos["observacion"],
                    datos["id_orden"]
                )
            )
            conexion.commit()
            return True
        except Error as e:
            if conexion:
                conexion.rollback()
            raise ErrorApp(f"Error al actualizar orden: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def eliminar(self, id_val):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor()
            cursor.execute(
                "DELETE FROM ordenes WHERE id_orden = %s",
                (id_val,)
            )
            conexion.commit()
            return True
        except Error as e:
            if conexion:
                conexion.rollback()
            raise ErrorApp(f"Error al eliminar orden: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()

    def contar(self):
        conexion = None
        cursor = None
        try:
            conexion = self._conectar()
            cursor = conexion.cursor()
            cursor.execute("SELECT COUNT(*) FROM ordenes")
            return cursor.fetchone()[0]
        except Error as e:
            raise ErrorApp(f"Error al contar órdenes: {e}")
        finally:
            if cursor:
                cursor.close()
            if conexion and conexion.is_connected():
                conexion.close()
