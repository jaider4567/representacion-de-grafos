class Grafo:
    def __init__(self, representacion):
        self.representacion = representacion
        self.nodos = 0
        self.datos = None

    #Funcion para cargar el grafo segun la representacion
    def cargar(self):
        if self.representacion == 1:
            self.cargar_matriz_adyacencia()
        elif self.representacion == 2:
            self.cargar_lista_adyacencia()
        elif self.representacion == 3:
            self.cargar_matriz_incidencia()
        elif self.representacion == 4:
            self.cargar_lista_incidencia()

    #Funcion para cargar el grafo desde un archivo de texto dependiendo del tipo de representacion
    def cargar_desde_archivo(self, ruta, tipo):
        with open(ruta, "r") as f:
            lineas = [line.strip() for line in f if line.strip()]

        if tipo == 1:  # Matriz de adyacencia
            self.nodos = len(lineas)
            self.datos = [list(map(int, linea.split())) for linea in lineas]

        elif tipo == 2:  # Lista de adyacencia
            lista = {}
            for linea in lineas:
                nodo, vecinos = linea.split(":")
                lista[int(nodo)] = list(map(int, vecinos.strip().split())) if vecinos.strip() else []
            self.datos = lista
            self.nodos = len(lista)

        elif tipo == 3:  # Matriz de incidencia
            self.nodos = len(lineas)
            self.aristas = len(lineas[0].split())
            self.datos = [list(map(int, linea.split())) for linea in lineas]

        elif tipo == 4:  # Lista de incidencia
            lista = {}
            contador = 0
            for linea in lineas:
                arista, nodos = linea.split(":")
                lista[contador] = list(map(int, nodos.strip().split()))
                contador += 1
            self.datos = lista
            self.nodos = max(max(v) for v in self.datos.values()) + 1
            self.aristas = len(lista)

    # Funcion para cargar la matriz de adyacencia desde consola
    def cargar_matriz_adyacencia(self):
        self.nodos = int(input("Ingrese el número de nodos: "))
        matriz = []
        # Leer cada fila de la matriz y agregarla a la lista
        for i in range(self.nodos):
            fila = list(map(float, input(f"Fila {i}: ").split()))
            matriz.append(fila)
        self.datos = matriz

    # Funcion para cargar la lista de adyacencia desde consola
    def cargar_lista_adyacencia(self):
        self.nodos = int(input("Ingrese el número de nodos: "))
        lista = {}
        # Leer vecinos para cada nodo y agregarlos al diccionario
        for i in range(self.nodos):
            vecinos = input(f"Ingrese vecinos del nodo {i}: ").split()
            lista[i] = [int(v) for v in vecinos]
        self.datos = lista

      # Funcion para cargar la matriz de incidencia desde consola
    def cargar_matriz_incidencia(self):
        self.nodos = int(input("Ingrese el número de nodos: "))
        self.aristas = int(input("Ingrese el número de aristas: "))
        print("Ingrese la matriz de incidencia fila por fila (0 = no conectado, 1 = conectado):")
        
        matriz = []
        # Leer cada fila de la matriz y agregarla a la lista
        for i in range(self.nodos):
            fila = list(map(int, input(f"Fila {i}: ").split()))
            if len(fila) != self.aristas:
                print("❌ Error: cada fila debe tener exactamente", self.aristas, "valores.")
                return
            matriz.append(fila)
        
        self.datos = matriz

    # Funcion para cargar la lista de incidencia desde consola
    def cargar_lista_incidencia(self):
        self.nodos = int(input("Ingrese el número de nodos: "))
        aristas = int(input("Ingrese el número de aristas: "))
        lista = {i: [] for i in range(self.nodos)}
        # Leer cada arista y agregarla a la lista
        for _ in range(aristas):
            u, v, w = map(float, input("Ingrese arista (u v peso): ").split())
            u, v = int(u), int(v)
            lista[u].append((v, w))
            lista[v].append((u, w))
        self.datos = lista

    # Funcion para mostrar el grafo
    def mostrar(self):
        if self.representacion == 1:
            print("Matriz de Adyacencia:")
            for fila in self.datos:
                print(fila)
        elif self.representacion == 2:
            print("Lista de Adyacencia:")
            for k, v in self.datos.items():
                print(f"{k}: {v}")
        elif self.representacion == 3:
            print("Matriz de Incidencia (nodos en orden):", list(range(self.nodos)))
            for fila in self.datos:
                print(fila)
        elif self.representacion == 4:
            print("Lista de Incidencia:")
            for k, v in self.datos.items():
                print(f"{k}: {v}")

    # Funcion para agregar un nodo
    def agregar_nodo(self):
        if self.representacion == 1:  # Matriz de adyacencia
            # expandir matriz
            for fila in self.datos:
                fila.append(0)
            self.datos.append([0] * (self.nodos + 1))

            # pedir relaciones
            print(f"Ingrese conexiones del nodo {self.nodos} con los demás nodos (0 o 1):")
            for i in range(self.nodos):
                peso = int(input(f"¿Conectar {self.nodos} -> {i}? (peso, 0 si no): "))
                if peso > 0:
                    self.datos[self.nodos][i] = peso
                    self.datos[i][self.nodos] = peso

        elif self.representacion == 2:  # Lista de adyacencia
            self.datos[self.nodos] = []
            print(f"Ingrese conexiones del nodo {self.nodos} con los demás nodos (separados por espacio, vacío si ninguno):")
            vecinos = input().strip()
            if vecinos:
                vecinos = list(map(int, vecinos.split()))
                self.datos[self.nodos] = vecinos
                for v in vecinos:
                    if v in self.datos:
                        self.datos[v].append(self.nodos)

        elif self.representacion == 3:  # Matriz de incidencia
            # Agregar fila para el nuevo nodo
            nueva_fila = [0] * self.aristas
            self.datos.append(nueva_fila)

            print(f"¿Desea agregar aristas que conecten el nodo {self.nodos} con otros nodos? (s/n)")
            resp = input().lower()
            while resp == "s":
                destino = int(input(f"Conectar {self.nodos} con: "))
                if 0 <= destino < self.nodos:
                    # crear nueva columna (nueva arista)
                    for i in range(len(self.datos)):
                        self.datos[i].append(0)
                    self.aristas += 1
                    self.datos[self.nodos][-1] = 1
                    self.datos[destino][-1] = 1
                resp = input("¿Agregar otra arista? (s/n): ").lower()

        elif self.representacion == 4:  # Lista de incidencia
            self.datos[self.nodos] = []
            print(f"¿Desea agregar aristas que conecten el nodo {self.nodos} con otros nodos? (s/n)")
            resp = input().lower()
            while resp == "s":
                destino = int(input(f"Conectar {self.nodos} con: "))
                if 0 <= destino < self.nodos:
                    arista_id = f"a{len(self.datos) + 1}"
                    self.datos[arista_id] = [self.nodos, destino]
                resp = input("¿Agregar otra arista? (s/n): ").lower()

        self.nodos += 1
        print(f"Nodo {self.nodos - 1} agregado y conectado.")

    # Funcion para eliminar un nodo
    def eliminar_nodo(self, nodo):
        if nodo < 0 or nodo >= self.nodos:
            print("Nodo inválido.")
            return

        if self.representacion == 1:  # matriz adyacencia
            # Eliminar fila del nodo
            self.datos.pop(nodo)
            # Eliminar columna del nodo en todas las filas restantes
            for fila in self.datos:
                fila.pop(nodo)
            
        elif self.representacion == 2:  # lista adyacencia
            # Eliminar el nodo del diccionario
            self.datos.pop(nodo)
            # Eliminar referencias al nodo en las listas de otros nodos
            for k in list(self.datos.keys()):
                self.datos[k] = [v for v in self.datos[k] if v != nodo]
                # Actualizar índices de nodos mayores al eliminado
                self.datos[k] = [v-1 if v > nodo else v for v in self.datos[k]]
            
            # Renumerar los nodos
            nuevo_datos = {}
            for k in sorted(self.datos.keys()):
                nueva_clave = k if k < nodo else k - 1
                nuevo_datos[nueva_clave] = self.datos[k]
            self.datos = nuevo_datos
            
        elif self.representacion == 3:  # matriz incidencia
            # Identificar aristas que contienen el nodo a eliminar
            aristas_a_eliminar = []
            
            # Buscar aristas donde el nodo tiene conexión
            for j in range(self.aristas):
                if self.datos[nodo][j] == 1:
                    aristas_a_eliminar.append(j)
            
            # Eliminar la fila del nodo
            self.datos.pop(nodo)
            
            # Eliminar columnas de aristas que conectaban con el nodo eliminado
            for j in sorted(aristas_a_eliminar, reverse=True):
                for fila in self.datos:
                    fila.pop(j)
                self.aristas -= 1
            
            print(f"🗑️  Se eliminaron {len(aristas_a_eliminar)} arista(s) conectada(s) al nodo {nodo}")
            
        elif self.representacion == 4:  # lista incidencia
            # Eliminar el nodo del diccionario
            self.datos.pop(nodo)
            # Eliminar conexiones del nodo eliminado
            for k in list(self.datos.keys()):
                self.datos[k] = [(v, w) for v, w in self.datos[k] if v != nodo]
                # Actualizar índices de nodos mayores al eliminado
                self.datos[k] = [(v-1 if v > nodo else v, w) for v, w in self.datos[k]]
            
            # reenumerar los nodos
            nuevo_datos = {}
            for k in sorted(self.datos.keys()):
                nueva_clave = k if k < nodo else k - 1
                nuevo_datos[nueva_clave] = self.datos[k]
            self.datos = nuevo_datos

        self.nodos -= 1
        print(f"Nodo {nodo} eliminado exitosamente.")
        

def menu():
    print("1. Matriz de adyacencia")
    print("2. Lista de adyacencia")
    print("3. Matriz de incidencia (no dirigida)")
    print("4. Lista de incidencia (no dirigida)")
    opcion = int(input("Seleccione la representación (1-4): "))
    grafo = Grafo(opcion)

    # Preguntar modo de entrada
    modo = input("¿Desea ingresar datos por consola (c) o archivo (a)? ").strip().lower()

    if modo == "c":
        grafo.cargar()
    elif modo == "a":
        ruta = input("Ingrese la ruta del archivo de texto: ").strip()
        grafo.cargar_desde_archivo(ruta, opcion)
    else:
        print("Opción inválida, se usará modo consola por defecto.")
        grafo.cargar()

    # Menú de opciones
    while True:
        print("\nOpciones:")
        print("1. Agregar nodo")
        print("2. Eliminar nodo")
        print("3. Visualizar grafo")
        print("4. Salir")
        op = int(input("Seleccione: "))
        if op == 1:
            grafo.agregar_nodo()
        elif op == 2:
            nodo = int(input("Nodo a eliminar: "))
            grafo.eliminar_nodo(nodo)
        elif op == 3:
            grafo.mostrar()
        else:
            break


if __name__ == "__main__":
    menu()
