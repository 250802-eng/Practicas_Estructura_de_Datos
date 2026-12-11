from nodos import NodoSimple, NodoDoble


class MatrizCamas:
    """Único componente que usa list de tamaño fijo N x M inicializado con None."""
    def __init__(self, pisos, habitaciones):
        self.pisos = pisos
        self.habitaciones = habitaciones
        self.grid = [[None for _ in range(habitaciones)] for _ in range(pisos)]

    def asignar_cama(self, piso, hab, paciente):
        if not (0 <= piso < self.pisos and 0 <= hab < self.habitaciones):
            raise IndexError("Error: Piso o habitación fuera de rango.")
        if self.grid[piso][hab] is not None:
            raise ValueError(f"Error: La cama Piso {piso}-Hab {hab} ya está ocupada.")
        self.grid[piso][hab] = paciente
        paciente.piso = piso
        paciente.habitacion = hab

    def liberar_cama(self, piso, hab):
        if 0 <= piso < self.pisos and 0 <= hab < self.habitaciones:
            self.grid[piso][hab] = None

    def buscar_cama_libre(self):
        for i in range(self.pisos):
            for j in range(self.habitaciones):
                if self.grid[i][j] is None:
                    return (i, j)
        return None

    def mostrar_matriz(self):
        print("\n--- MAPA DE CAMAS DEL HOSPITAL (Pisos x Habitaciones) ---")
        for i in range(self.pisos):
            fila_str = f"Piso {i}: "
            for j in range(self.habitaciones):
                celda = self.grid[i][j]
                estado = f"[ID:{celda.id_paciente}]" if celda else "[LIBRE]"
                fila_str += f"Hab {j}:{estado:<9} "
            print(fila_str)


class ColaUrgencias:
    """Cola FIFO (First-In, First-Out) para recepción de pacientes."""
    def __init__(self):
        self.frente = None
        self.final = None

    def is_empty(self):
        return self.frente is None

    def enqueue(self, dato):
        nuevo = NodoSimple(dato)
        if self.is_empty():
            self.frente = nuevo
            self.final = nuevo
        else:
            self.final.siguiente = nuevo
            self.final = nuevo

    def dequeue(self):
        if self.is_empty():
            raise RuntimeError("Underflow: No hay pacientes en la cola de urgencias.")
        dato = self.frente.dato
        self.frente = self.frente.siguiente
        if self.frente is None:
            self.final = None
        return dato

    def peek(self):
        return None if self.is_empty() else self.frente.dato

    def mostrar(self):
        print("\n--- COLA DE URGENCIAS (Triage - Orden FIFO) ---")
        if self.is_empty():
            print("Cola vacía.")
            return
        actual = self.frente
        pos = 1
        while actual is not None:
            print(f"{pos}. {actual.dato}")
            actual = actual.siguiente
            pos += 1


class PilaInsumos:
    """Pila LIFO (Last-In, First-Out) con control de capacidad (Overflow/Underflow)."""
    def __init__(self, capacidad_max=10):
        self.tope = None
        self.tamano = 0
        self.capacidad_max = capacidad_max

    def is_empty(self):
        return self.tope is None

    def push(self, dato):
        if self.tamano >= self.capacidad_max:
            raise OverflowError("Overflow: El estante de insumos quirúrgicos está lleno.")
        nuevo = NodoSimple(dato)
        nuevo.siguiente = self.tope
        self.tope = nuevo
        self.tamano += 1

    def pop(self):
        if self.is_empty():
            raise RuntimeError("Underflow: No hay insumos quirúrgicos disponibles en bodega.")
        dato = self.tope.dato
        self.tope = self.tope.siguiente
        self.tamano -= 1
        return dato

    def peek(self):
        return None if self.is_empty() else self.tope.dato

    def mostrar(self):
        print(f"\n--- PILA DE INSUMOS QUIRÚRGICOS (LIFO - {self.tamano}/{self.capacidad_max}) ---")
        if self.is_empty():
            print("Sin insumos en existencia.")
            return
        actual = self.tope
        while actual is not None:
            marca = " <-- TOPE (Siguiente a usar)" if actual == self.tope else ""
            print(f"* {actual.dato}{marca}")
            actual = actual.siguiente


class ListaCircularGuardias:
    """Lista Circular con puntero móvil para rotación equitativa de médicos."""
    def __init__(self):
        self.primero = None
        self.ultimo = None
        self.turno_actual = None

    def insertar(self, medico):
        nuevo = NodoSimple(medico)
        if self.primero is None:
            self.primero = nuevo
            self.ultimo = nuevo
            nuevo.siguiente = self.primero
            self.turno_actual = nuevo
        else:
            self.ultimo.siguiente = nuevo
            nuevo.siguiente = self.primero
            self.ultimo = nuevo

    def asignar_y_rotar(self):
        if self.turno_actual is None:
            raise RuntimeError("No hay médicos registrados en la guardia.")
        medico = self.turno_actual.dato
        self.turno_actual = self.turno_actual.siguiente
        return medico

    def mostrar(self):
        print("\n--- LISTA CIRCULAR DE GUARDIAS MÉDICAS ---")
        if self.primero is None:
            print("Sin médicos registrados.")
            return
        actual = self.primero
        while True:
            indicador = " <-- EN TURNO ACTUAL" if actual == self.turno_actual else ""
            print(f"-> {actual.dato}{indicador}")
            actual = actual.siguiente
            if actual == self.primero:  # Condición de parada para evitar ciclo infinito
                break


class ListaDobleInternados:
    """Lista Doblemente Enlazada para gestión bidireccional y eliminación intermedia."""
    def __init__(self):
        self.cabeza = None
        self.cola = None
        self.cursor = None  # Puntero para auditoría paso a paso

    def insertar_final(self, paciente):
        nuevo = NodoDoble(paciente)
        if self.cabeza is None:
            self.cabeza = nuevo
            self.cola = nuevo
            self.cursor = nuevo
        else:
            self.cola.siguiente = nuevo
            nuevo.anterior = self.cola
            self.cola = nuevo

    def eliminar_por_id(self, id_paciente):
        actual = self.cabeza
        while actual is not None:
            if actual.dato.id_paciente == id_paciente:
                # Actualizar cursor de auditoría si apuntaba al nodo eliminado
                if self.cursor == actual:
                    self.cursor = actual.siguiente if actual.siguiente else actual.anterior

                # Caso 1: Único nodo
                if actual == self.cabeza and actual == self.cola:
                    self.cabeza = None
                    self.cola = None
                # Caso 2: Eliminar cabeza
                elif actual == self.cabeza:
                    self.cabeza = actual.siguiente
                    self.cabeza.anterior = None
                # Caso 3: Eliminar cola
                elif actual == self.cola:
                    self.cola = actual.anterior
                    self.cola.siguiente = None
                # Caso 4: Eliminar nodo intermedio
                else:
                    actual.anterior.siguiente = actual.siguiente
                    actual.siguiente.anterior = actual.anterior

                return actual.dato
            actual = actual.siguiente
        return None

    def avanzar_cursor(self):
        if self.cursor and self.cursor.siguiente:
            self.cursor = self.cursor.siguiente
        return self.cursor.dato if self.cursor else None

    def retroceder_cursor(self):
        if self.cursor and self.cursor.anterior:
            self.cursor = self.cursor.anterior
        return self.cursor.dato if self.cursor else None

    def mostrar_adelante(self):
        print("\n--- PACIENTES INTERNADOS (Recorrido Inicio -> Fin) ---")
        if self.cabeza is None:
            print("No hay pacientes internados.")
            return
        actual = self.cabeza
        while actual is not None:
            marca = " [AUDITORÍA AQUÍ]" if actual == self.cursor else ""
            print(f"<-> {actual.dato}{marca}")
            actual = actual.siguiente

    def mostrar_atras(self):
        print("\n--- PACIENTES INTERNADOS (Recorrido Inverso Fin -> Inicio) ---")
        if self.cola is None:
            print("No hay pacientes internados.")
            return
        actual = self.cola
        while actual is not None:
            print(f"<-> {actual.dato}")
            actual = actual.anterior


class ListaSimpleAltas:
    """Lista Simplemente Enlazada para bitácora histórica de pacientes dados de alta."""
    def __init__(self):
        self.cabeza = None

    def insertar_inicio(self, paciente):
        nuevo = NodoSimple(paciente)
        nuevo.siguiente = self.cabeza
        self.cabeza = nuevo

    def insertar_final(self, paciente):
        nuevo = NodoSimple(paciente)
        if self.cabeza is None:
            self.cabeza = nuevo
            return
        actual = self.cabeza
        while actual.siguiente is not None:
            actual = actual.siguiente
        actual.siguiente = nuevo

    def buscar_por_id(self, id_paciente):
        actual = self.cabeza
        while actual is not None:
            if actual.dato.id_paciente == id_paciente:
                return actual.dato
            actual = actual.siguiente
        return None

    def clonar(self):
        """Crea una copia enlazada para ordenar reportes sin alterar el orden histórico."""
        copia = ListaSimpleAltas()
        actual = self.cabeza
        while actual is not None:
            copia.insertar_final(actual.dato)
            actual = actual.siguiente
        return copia

    def mostrar(self):
        print("\n--- BITÁCORA HISTÓRICA DE ALTAS (Lista Simple) ---")
        if self.cabeza is None:
            print("Aún no se han registrado altas.")
            return
        actual = self.cabeza
        while actual is not None:
            print(f"-> {actual.dato}")
            actual = actual.siguiente