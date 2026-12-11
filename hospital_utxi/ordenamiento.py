def obtener_valor_criterio(paciente, criterio):
    """Extrae el atributo de comparación según el criterio elegido."""
    if criterio == "id":
        return paciente.id_paciente
    elif criterio == "prioridad":
        return paciente.prioridad
    elif criterio == "llegada":
        return paciente.orden_llegada
    raise ValueError("Criterio de ordenamiento no válido.")


# =====================================================================
# ALGORITMO 1: MERGESORT SOBRE LISTA ENLAZADA (Divide y Vencerás O(n log n))
# =====================================================================
def mergesort_lista(cabeza, criterio="prioridad"):
    if cabeza is None or cabeza.siguiente is None:
        return cabeza

    mitad = _obtener_mitad(cabeza)
    siguiente_mitad = mitad.siguiente
    mitad.siguiente = None  # Romper enlace para dividir en dos sublistas

    izquierda = mergesort_lista(cabeza, criterio)
    derecha = mergesort_lista(siguiente_mitad, criterio)

    return _mezclar(izquierda, derecha, criterio)


def _obtener_mitad(cabeza):
    lento = cabeza
    rapido = cabeza
    while rapido.siguiente is not None and rapido.siguiente.siguiente is not None:
        lento = lento.siguiente
        rapido = rapido.siguiente.siguiente
    return lento


def _mezclar(izq, der, criterio):
    if izq is None:
        return der
    if der is None:
        return izq

    val_izq = obtener_valor_criterio(izq.dato, criterio)
    val_der = obtener_valor_criterio(der.dato, criterio)

    if val_izq <= val_der:
        resultado = izq
        resultado.siguiente = _mezclar(izq.siguiente, der, criterio)
    else:
        resultado = der
        resultado.siguiente = _mezclar(izq, der.siguiente, criterio)
    return resultado


# =====================================================================
# ALGORITMO 2: ORDENAMIENTO POR INSERCIÓN EN LISTA ENLAZADA (O(n^2))
# =====================================================================
def insercion_lista(cabeza, criterio="id"):
    ordenada = None
    actual = cabeza

    while actual is not None:
        siguiente_nodo = actual.siguiente
        ordenada = _insertar_ordenado(ordenada, actual, criterio)
        actual = siguiente_nodo

    return ordenada


def _insertar_ordenado(cabeza_ordenada, nuevo_nodo, criterio):
    val_nuevo = obtener_valor_criterio(nuevo_nodo.dato, criterio)

    if cabeza_ordenada is None or val_nuevo < obtener_valor_criterio(cabeza_ordenada.dato, criterio):
        nuevo_nodo.siguiente = cabeza_ordenada
        return nuevo_nodo

    actual = cabeza_ordenada
    while (actual.siguiente is not None and
           obtener_valor_criterio(actual.siguiente.dato, criterio) <= val_nuevo):
        actual = actual.siguiente

    nuevo_nodo.siguiente = actual.siguiente
    actual.siguiente = nuevo_nodo
    return cabeza_ordenada