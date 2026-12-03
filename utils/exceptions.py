class ErrorApp(Exception):
    """Excepción general de la aplicación."""

    def __init__(self, mensaje: str = "Ocurrió un error en la aplicación."):
        self.mensaje = mensaje
        super().__init__(self.mensaje)