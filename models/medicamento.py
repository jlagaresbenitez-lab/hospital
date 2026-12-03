class Medicamento:
    """Entidad Medicamento."""

    def __init__(
        self,
        nombre: str,
        presentacion: str,
        stock: int = 0,
        precio_unitario: float = 0.0,
        id_medicamento: int | None = None,
    ):
        self.id_medicamento = int(id_medicamento) if id_medicamento is not None else None
        nombre_limpio = str(nombre).strip()
        if not nombre_limpio:
            raise ValueError("El nombre del medicamento es obligatorio.")
        self.nombre = nombre_limpio
        presentacion_limpia = str(presentacion).strip()
        if not presentacion_limpia:
            raise ValueError("La presentación del medicamento es obligatoria.")
        self.presentacion = presentacion_limpia
        stock_int = int(stock)
        if stock_int < 0:
            raise ValueError("El stock del medicamento no puede ser negativo.")
        self.stock = stock_int
        precio_float = float(precio_unitario)
        if precio_float < 0:
            raise ValueError("El precio unitario del medicamento no puede ser negativo.")
        self.precio_unitario = precio_float

    def to_dict(self) -> dict:
        return {
            "id_medicamento": self.id_medicamento,
            "nombre": self.nombre,
            "presentacion": self.presentacion,
            "stock": self.stock,
            "precio_unitario": self.precio_unitario,
        }

    def __str__(self) -> str:
        return (
            f"Medicamento(id={self.id_medicamento}, nombre='{self.nombre}', "
            f"presentacion='{self.presentacion}', stock={self.stock}, "
            f"precio_unitario={self.precio_unitario})"
        )