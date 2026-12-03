class AppError(Exception):
    """Error base controlado de la aplicación."""


class ValidacionError(AppError):
    """Error lanzado cuando un dato no cumple las reglas de la entidad."""


class BaseDatosError(AppError):
    """Error lanzado cuando ocurre un fallo en MySQL o en un procedimiento."""