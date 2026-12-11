class Paciente:
    """Representa un paciente dentro del flujo hospitalario."""
    def __init__(self, id_paciente, nombre, edad, prioridad, diagnostico, orden_llegada):
        self.id_paciente = id_paciente
        self.nombre = nombre
        self.edad = edad
        self.prioridad = prioridad  # 1: Crítica (Rojo), 2: Urgente (Amarillo), 3: Estable (Verde)
        self.diagnostico = diagnostico
        self.orden_llegada = orden_llegada
        self.piso = None
        self.habitacion = None
        self.medico_asignado = None
        self.kit_asignado = None

    def __str__(self):
        ubicacion = f"Piso {self.piso}-Hab {self.habitacion}" if self.piso is not None else "En espera/Alta"
        medico = self.medico_asignado if self.medico_asignado else "Sin asignar"
        return (f"[ID: {self.id_paciente} | Prio: {self.prioridad} | Llegada: #{self.orden_llegada}] "
                f"{self.nombre} ({self.edad}a) - {self.diagnostico} | {ubicacion} | Dr. {medico}")


class Medico:
    """Representa a un médico de guardia en la Lista Circular."""
    def __init__(self, cedula, nombre, especialidad):
        self.cedula = cedula
        self.nombre = nombre
        self.especialidad = especialidad

    def __str__(self):
        return f"Dr(a). {self.nombre} ({self.especialidad} - Céd. {self.cedula})"


class InsumoQuirurgico:
    """Representa un kit o lote médico apilable en la Pila (LIFO)."""
    def __init__(self, codigo_lote, descripcion, caducidad):
        self.codigo_lote = codigo_lote
        self.descripcion = descripcion
        self.caducidad = caducidad

    def __str__(self):
        return f"Lote {self.codigo_lote}: {self.descripcion} (Cad: {self.caducidad})"