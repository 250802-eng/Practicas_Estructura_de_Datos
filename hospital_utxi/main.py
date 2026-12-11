from modelos import Paciente, Medico, InsumoQuirurgico
from estructuras import (
    MatrizCamas, ColaUrgencias, PilaInsumos,
    ListaCircularGuardias, ListaDobleInternados, ListaSimpleAltas
)
from ordenamiento import mergesort_lista, insercion_lista


class SistemaHospital:
    def __init__(self):
        self.matriz_camas = MatrizCamas(pisos=3, habitaciones=4)  # 12 camas
        self.cola_urgencias = ColaUrgencias()
        self.pila_insumos = PilaInsumos(capacidad_max=12)
        self.guardias = ListaCircularGuardias()
        self.internados = ListaDobleInternados()
        self.historial_altas = ListaSimpleAltas()
        self.contador_llegada = 1

    def precargar_datos(self):
        """Precarga 10 registros operativos distribuidos en las estructuras."""
        # 1. Médicos en Lista Circular (3 registros)
        self.guardias.insertar(Medico("M-101", "Valeria Mendoza", "Urgencias"))
        self.guardias.insertar(Medico("M-205", "Carlos Salgado", "Cirugía General"))
        self.guardias.insertar(Medico("M-309", "Elena Ríos", "Medicina Interna"))

        # 2. Insumos en Pila LIFO (4 registros)
        self.pila_insumos.push(InsumoQuirurgico("LOT-01", "Kit Sutura Básica", "2027-05"))
        self.pila_insumos.push(InsumoQuirurgico("LOT-02", "Set Catéter Venoso", "2027-08"))
        self.pila_insumos.push(InsumoQuirurgico("LOT-03", "Kit Curación Mayor", "2028-01"))
        self.pila_insumos.push(InsumoQuirurgico("LOT-04", "Equipo Intubación", "2028-03"))

        # 3. Pacientes ya internados en Matriz + Lista Doble (3 registros)
        p1 = Paciente(104, "Sofía Ramírez", 34, 2, "Apendicitis aguda", self._siguiente_turno())
        p2 = Paciente(101, "Mateo Herrera", 58, 1, "Dolor torácico", self._siguiente_turno())
        p3 = Paciente(109, "Lucía Ortega", 27, 3, "Fractura de radio", self._siguiente_turno())

        for p in (p1, p2, p3):
            cama = self.matriz_camas.buscar_cama_libre()
            p.medico_asignado = self.guardias.asignar_y_rotar().nombre
            p.kit_asignado = self.pila_insumos.pop().codigo_lote
            self.matriz_camas.asignar_cama(cama[0], cama[1], p)
            self.internados.insertar_final(p)

        # 4. Pacientes esperando en Cola de Urgencias (3 registros)
        self.cola_urgencias.enqueue(Paciente(112, "Diego Morales", 41, 1, "Trauma craneal", self._siguiente_turno()))
        self.cola_urgencias.enqueue(Paciente(107, "Ana Castillo", 19, 3, "Infección respiratoria", self._siguiente_turno()))
        self.cola_urgencias.enqueue(Paciente(115, "Roberto Núñez", 65, 2, "Descompensación diabética", self._siguiente_turno()))

        # 5. Pacientes ya dados de alta en Lista Simple (2 registros)
        alta1 = Paciente(98, "Camila Vargas", 29, 3, "Esguince cervical", 0)
        alta2 = Paciente(95, "Jorge Méndez", 50, 1, "Crisis hipertensiva", 0)
        self.historial_altas.insertar_final(alta1)
        self.historial_altas.insertar_final(alta2)

        print("\n[OK] Datos precargados correctamente (15 registros activos entre todas las estructuras).")

    def _siguiente_turno(self):
        actual = self.contador_llegada
        self.contador_llegada += 1
        return actual

    def registrar_urgencia(self):
        id_p = int(input("ID del paciente (entero): "))
        nombre = input("Nombre completo: ")
        edad = int(input("Edad: "))
        prioridad = int(input("Prioridad (1=Crítica, 2=Urgente, 3=Estable): "))
        if prioridad not in (1, 2, 3):
            raise ValueError("La prioridad debe ser 1, 2 o 3.")
        diag = input("Diagnóstico inicial: ")
        paciente = Paciente(id_p, nombre, edad, prioridad, diag, self._siguiente_turno())
        self.cola_urgencias.enqueue(paciente)
        print(f"[OK] {nombre} ingresó a la Cola de Urgencias.")

    def ingresar_a_cama(self):
        """FLUJO CONECTADO: Cola -> Cama Libre Matriz -> Médico Circular -> Kit Pila -> Lista Doble."""
        if self.cola_urgencias.is_empty():
            raise RuntimeError("No hay pacientes en la cola de urgencias.")

        cama_libre = self.matriz_camas.buscar_cama_libre()
        if cama_libre is None:
            raise RuntimeError("Hospital lleno: No hay camas disponibles en la matriz.")

        if self.pila_insumos.is_empty():
            raise RuntimeError("Sin insumos quirúrgicos en la pila para ingresar paciente.")

        # Extraer de Cola (FIFO) y consumir recursos conectados
        paciente = self.cola_urgencias.dequeue()
        medico = self.guardias.asignar_y_rotar()
        insumo = self.pila_insumos.pop()

        paciente.medico_asignado = medico.nombre
        paciente.kit_asignado = insumo.codigo_lote

        # Asignar en Matriz y registrar en Lista Doble
        self.matriz_camas.asignar_cama(cama_libre[0], cama_libre[1], paciente)
        self.internados.insertar_final(paciente)

        print(f"\n[INGRESO EXITOSO] {paciente.nombre} asignado a Piso {cama_libre[0]}-Hab {cama_libre[1]}.")
        print(f"   -> Médico asignado (Circular): {medico.nombre}")
        print(f"   -> Insumo utilizado (Pila): {insumo.codigo_lote}")

    def dar_alta_medica(self):
        """FLUJO CONECTADO: Lista Doble -> Libera Matriz -> Pasa a Lista Simple."""
        id_p = int(input("Ingrese el ID del paciente internado a dar de alta: "))
        paciente = self.internados.eliminar_por_id(id_p)
        if paciente is None:
            raise ValueError(f"No se encontró ningún paciente internado con ID {id_p}.")

        self.matriz_camas.liberar_cama(paciente.piso, paciente.habitacion)
        paciente.piso = None
        paciente.habitacion = None
        self.historial_altas.insertar_inicio(paciente)
        print(f"[ALTA EXITOSA] {paciente.nombre} liberó su cama y pasó a la Bitácora de Altas.")

    def auditar_internados(self):
        """Navegación paso a paso usando punteros siguiente y anterior de la Lista Doble."""
        if self.internados.cursor is None:
            print("No hay pacientes internados para auditar.")
            return
        while True:
            print(f"\nPaciente en revisión actual: {self.internados.cursor.dato}")
            op = input("[S] Siguiente | [A] Anterior | [X] Salir de auditoría: ").strip().upper()
            if op == "S":
                self.internados.avanzar_cursor()
            elif op == "A":
                self.internados.retroceder_cursor()
            elif op == "X":
                break

    def generar_reporte_ordenado(self):
        print("\n--- GENERAR REPORTE ORDENADO DE ALTAS ---")
        if self.historial_altas.cabeza is None:
            print("No hay altas registradas para ordenar.")
            return

        print("1. Mergesort (Ordenar por Prioridad médica)")
        print("2. Inserción (Ordenar por ID de paciente)")
        opcion = input("Seleccione método: ").strip()

        copia_lista = self.historial_altas.clonar()
        if opcion == "1":
            copia_lista.cabeza = mergesort_lista(copia_lista.cabeza, criterio="prioridad")
            print("\n>>> REPORTE ORDENADO POR PRIORIDAD (MERGESORT) <<<")
        elif opcion == "2":
            copia_lista.cabeza = insercion_lista(copia_lista.cabeza, criterio="id")
            print("\n>>> REPORTE ORDENADO POR ID (INSERCIÓN) <<<")
        else:
            raise ValueError("Opción de ordenamiento inválida.")

        copia_lista.mostrar()


def menu():
    sistema = SistemaHospital()
    sistema.precargar_datos()

    while True:
        print("\n" + "=" * 55)
        print("   SISTEMA DE GESTIÓN HOSPITALARIA - UTXI")
        print("=" * 55)
        print("1. Registrar paciente en Cola de Urgencias (enqueue)")
        print("2. Atender urgencia e internar (Cola -> Matriz -> Doble)")
        print("3. Dar de alta a paciente (Doble -> Matriz -> Simple)")
        print("4. Reabastecer insumo quirúrgico (push a Pila)")
        print("5. Ver estado de todas las estructuras (Matriz, Cola, Pila, Circular)")
        print("6. Auditoría bidireccional de internados (Lista Doble)")
        print("7. Buscar paciente en bitácora de altas (Lista Simple)")
        print("8. Generar reporte ordenado (Mergesort / Inserción)")
        print("0. Salir")

        try:
            opcion = input("\nElige una opción: ").strip()
            if opcion == "1":
                sistema.registrar_urgencia()
            elif opcion == "2":
                sistema.ingresar_a_cama()
            elif opcion == "3":
                sistema.dar_alta_medica()
            elif opcion == "4":
                cod = input("Código de lote: ")
                desc = input("Descripción del insumo: ")
                cad = input("Fecha caducidad (AAAA-MM): ")
                sistema.pila_insumos.push(InsumoQuirurgico(cod, desc, cad))
                print("[OK] Insumo apilado correctamente.")
            elif opcion == "5":
                sistema.matriz_camas.mostrar_matriz()
                sistema.cola_urgencias.mostrar()
                sistema.pila_insumos.mostrar()
                sistema.guardias.mostrar()
                sistema.internados.mostrar_adelante()
                sistema.internados.mostrar_atras()
                sistema.historial_altas.mostrar()
            elif opcion == "6":
                sistema.auditar_internados()
            elif opcion == "7":
                id_b = int(input("ID del paciente a buscar en altas: "))
                res = sistema.historial_altas.buscar_por_id(id_b)
                print(f"Resultado: {res}" if res else "Paciente no encontrado en altas.")
            elif opcion == "8":
                sistema.generar_reporte_ordenado()
            elif opcion == "0":
                print("Saliendo del sistema...")
                break
            else:
                print("[Aviso] Opción no válida.")
        except Exception as e:
            print(f"\n[ERROR CONTROLADO] {e}")


if __name__ == "__main__":
    menu()