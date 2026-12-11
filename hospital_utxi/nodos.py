class NodoSimple:
    """Unidad básica de memoria dinámica para Lista Simple, Cola, Pila y Circular."""
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None


class NodoDoble:
    """Unidad de memoria dinámica con doble enlace para navegación bidireccional."""
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None
        self.anterior = None