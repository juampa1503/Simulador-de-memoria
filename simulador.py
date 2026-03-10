import tkinter as tk
from tkinter import filedialog
import os 
from tabulate import tabulate

tiempo = 0
class proceso: 
    def __init__(self, id, tam, ti, ta, ejec, ent, sal):
        self.id = int(id)
        self.tam = int(tam)
        self.ti = int(ti)
        self.ta = int(ta)
        self.ejec = ejec    #unidades de tiempo que se ejecuto el proceso
        self.ent = ent      #tiempo en que entra a memoria      
        self.sal = sal      #tiempo en el que termina

class particion:
    def __init__(self, idparticion, dirinicio, tam, idproc, fi):
        self.idparticion = idparticion
        self.dirinicio = dirinicio
        self.tam = tam
        self.idproc = idproc
        self.fi = fi

    def disponible(self): 
        if self.idproc is None: 
            return True
        else:
            return False


def detectar_error(id, tam, ti, ta):
    try:
        id = int(id)
        tam = int(tam)
        ti = int(ti)
        ta = int(ta)

        if tam > 250:
            while True: 
                print(f'El proceso {id} con tamaño {tam} supera el tamaño de la particion mas grande (250kb) y no podrá ser asignado.')
                seguir = input("\nPresione 1 para continuar sin tener en cuenta el proceso, presione 2 para terminar el programa\nluego de presionar una tecla, presione enter ")
                if seguir == '2':
                    exit()
                elif seguir == '1':
                    os.system('cls')
                    return False
                else: 
                    print("\nSeleccione una opcion valida\n")

        return True

    except ValueError:
        while True:
            print("Hay un proceso mal definido.\n")
            print(f'Ingrese solo enteros en los siguientes datos: \n ID:{id} Tam:{tam} Ti:{ti} Ta:{ta}')
            seguir = input("\nPresione 1 para continuar sin tener en cuenta el proceso, presione 2 para terminar el programa\nluego de presionar una tecla, presione enter ")
            if seguir == '2':
                exit()
            elif seguir == '1':
                os.system('cls')
                return False

def imprimir_pantalla(opcion):
    global cpu
    global cola_listos
    global tiempo
    global mi_memoria
    global procesos
    os.system('cls')
    if opcion == 0:
        print('Estado inicial de la memoria')
    elif opcion == 1:
        print(f'Termino el quantum para P{cpu.id}')
    elif opcion == 2:
        print(f'El proceso P{cpu.id} terminó')
    elif opcion == 3: 
        print('Terminó la ejecución de los procesos')
    elif opcion == 4:
        if 'cpu' in globals() and cpu is not None:
            print(f'ingresa el proceso P{cpu.id} a usar el cpu')
    elif opcion == 5:
        nuevo = cola_listos[-1].id
        print(f'Ingresa el proceso P{nuevo} a cola de listos')
    elif opcion == 6: 
        print(f'se acepta un proceso a cola de listos y suspendidos')
    if opcion != 3:
        if opcion == 1 or opcion == 2:
            print(f'instante: {tiempo}')
        else:
             print(f'instante: {tiempo}')
        if 'cpu' in globals() and cpu is not None:
            print(f'proceso en el procesador: P{cpu.id}')
        else:
            print('No hay proceso en el procesador')
        headers = ["Id particion", "Direccion de inicio", "Tamaño de la particion", "Id proceso asignado", "Fragmentacion interna"]
        proces = [[0, 0, 100, "Sistema operativo", "-"], [1, 101, 250, mi_memoria.particiones[1].idproc, mi_memoria.particiones[1].fi], [2, 351, 150, mi_memoria.particiones[2].idproc, mi_memoria.particiones[2].fi], [3, 501, 50, mi_memoria.particiones[3].idproc, mi_memoria.particiones[3].fi]]
        print(tabulate(proces, headers=headers, tablefmt="fancy_grid"))
        print("Cola de listos: ")
        for p in cola_listos:
            print(f'P{p.id} ', end='')
        print("\nCola de listos y suspendidos:")
        for p in cola_listos_susp:
            print(f'P{p.id} ', end='')
        print("\nProcesos por admitir:")
        for p in procesos:
            print(f'P{p.id} ', end='')
        input("\nPulse enter para continuar")
    else:
        prom = 0
        print("\nESTADISTICAS")
        print("\nTiempo de retorno de cada proceso: ")
        for p in cola_terminados: 
            p.sal = p.sal - p.ta
            prom = prom + p.sal
            print(f'P{p.id}: {p.sal}')
        prom = prom / len(cola_terminados)
        print(f'\nTiempo de retorno promedio: {prom}')
        prom = 0
        print("\nTiempo de espera de cada proceso: ")
        for p in cola_terminados: 
            p.sal = p.sal - p.ti
            prom = prom + p.sal
            print(f'P{p.id}: {p.sal}')
        prom = prom / len(cola_terminados)
        print(f'\nTiempo de espera promedio: {prom}')
         
    
def sinarribo():
    global cola_listos
    global cola_listos_susp
    global procesos
    global tiempo
    if len(cola_listos) == 0 and len(procesos) > 0 and len(cola_listos_susp) == 0:
        tiempo +=1
    

def leerarchivo():
    global cola_listos
    global cola_listos_susp
    global tiempo
    global procesos
    cola_listos = []
    cola_listos_susp = []
    tiempo = 0
    elegir = True
    root = tk.Tk()
    root.withdraw()
    print("Bienvenido al simulador de Asignacion de memoria y planificador de procesos de Bitbuilders")

    while elegir:
        input("Pulse enter para seleccionar un archivo")
        arch = filedialog.askopenfilename(
            title="Selecciona un archivo",
            filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")]
            #agregar time
        )

        if arch:
            try:
                with open(arch, 'r') as archivo:
                    lineas = archivo.readlines()
                elegir = False
                os.system('cls')
            except Exception as e:
                print(f"Error al leer el archivo: {e}")
                continue
        else:
            print("Debe seleccionar un archivo para empezar\n")
            seguir = input("Si quiere salir del programa, pulse 1 y luego enter")
            if seguir == "1":
                exit()

    if len(lineas) > 10:
        print("La cantidad de procesos no puede ser más de 10.")
        while True:
            opcion = input(
                "Ingresa 1 si quiere seguir con los 10 primeros procesos, "
                "escribe 2 si quiere volver a seleccionar un archivo, "
                "o ingresa 3 si quiere salir del programa. Luego pulse enter: "
            )
            match opcion:
                case "1":
                    lineas = lineas[:11]  # Considera solo los 10 primeros procesos más la cabecera
                    os.system('cls')
                    break
                case "2":
                    return leerarchivo()  # Reinicia el proceso de selección
                case "3":
                    exit()
                case _:
                    print("Seleccione una opción válida")
    elif len(lineas) == 0:
        print("No existen procesos en el archivo\n")
        while True:
            opcion = input(
                "Si desea volver a seleccionar un archivo presione 1, si quiere terminar el programa seleccione 2. Luego pulse enter: "
            )
            if opcion == "2":
                exit()
            elif opcion == "1":
                os.system('cls')
                return leerarchivo()
            else:
                print("Seleccione una opción válida")

    procesos = []
    for line in lineas[1:]:  # Ignora la primera línea (cabecera)
        try:
            id, tam, ti, ta = line.strip().split(',')
            if detectar_error(id, tam, ti, ta):
                procesos.append(proceso(id, tam, ti, ta, 0, None, None))
        except ValueError:
            print(f"Error procesando la línea: {line}")
    procesos.sort(key=lambda x: x.ta)



def multiprogramacion(list, susp, proc,):
    if (len(list) + len(susp) == 5 and len(list) != 0) or (len(proc) == 0):
        return True 
    else:
        return False

class memoria:
    def __init__(self):
        self.particiones = [] 
    
    def setparticiones(self, particion):
        (self.particiones).append(particion)


    def worst_fit(self, tam):
        # Encuentra la partición con mayor tamaño disponible que pueda alojar el proceso
        worst = -1
        comp = -1
        for p in self.particiones:
            if p.disponible() and p.tam >= tam: 
                if p.tam > worst and p.idparticion != 0:  # Encuentra la partición más grande
                    worst = p.tam
                    comp = p.idparticion
        if comp == -1:
            print(f"No hay partición disponible para proceso de tamaño {tam}.")
        else:
            print(f"Proceso de tamaño {tam} asignado a partición {comp} con tamaño {worst}.")
        return comp


    def asignarmemoria(self): #Planificador largo plazo
        global cola_listos
        global cola_listos_susp
        global procesos
        global tiempo

        if tiempo == 0: 
            imprimir_pantalla(0)
        for p in procesos[:]:
            if multiprogramacion(cola_listos, cola_listos_susp, procesos) or (p.ta > tiempo):
                break
            par = self.worst_fit(p.tam)
            if (par == -1) or (par == 0):
                cola_listos_susp.append(p)
                op = 6
            else: 
                p.ent = tiempo
                cola_listos.append(p)
                self.particiones[par].idproc = p.id
                self.particiones[par].fi = self.particiones[par].tam - p.tam
                op = 5
            procesos.remove(p)
            imprimir_pantalla(op)
        sinarribo()
    
    def asignar_cola_listos(self): #planificador mediano plazo
        global cola_listos
        global cola_listos_susp
        global procesos
        if (len(cola_listos_susp) == 0):
            self.asignarmemoria()
        else:
            for p in cola_listos_susp[:]:
                par = self.worst_fit(p.tam)
                if (par != -1) and (par !=0):
                    p.ent = tiempo
                    cola_listos.append(p)
                    self.particiones[par].idproc = p.id
                    self.particiones[par].fi = self.particiones[par].tam - p.tam
                    cola_listos_susp.remove(p)
                    imprimir_pantalla(5)
                

    
leerarchivo()
mi_memoria = memoria()
mi_memoria.setparticiones(particion(0, 0, 100, None, None))
mi_memoria.setparticiones(particion(1, 101, 250, None, None))
mi_memoria.setparticiones(particion(2, 351, 150, None, None))
mi_memoria.setparticiones(particion(3, 501, 50, None, None))

mi_memoria.asignarmemoria()

cola_terminados = []

def planificacadorcp():
    global cola_listos
    global cola_listos_susp
    global tiempo
    global cola_terminados
    global mi_memoria
    global cpu

    q = 0
    if len(cola_listos) > 0:
        # En lugar de usar pop, accedemos al primer elemento directamente
        cpu = cola_listos[0]
        imprimir_pantalla(4)

        while (q < 3) and (cpu.ti > cpu.ejec):
            cpu.ejec += 1
            q += 1
            tiempo += 1
            mi_memoria.asignarmemoria()

        if cpu.ti == cpu.ejec:
            imprimir_pantalla(2)
            cpu.sal = tiempo
            for part in mi_memoria.particiones:
                if part.idproc == cpu.id:
                    part.idproc = None
                    part.fi = None
            cola_terminados.append(cpu)

            # Remover manualmente el proceso terminado de la cola_listos
            cola_listos.remove(cpu)

            # Llamar a la función para asignar la cola de listos
            mi_memoria.asignar_cola_listos()
        else:
            imprimir_pantalla(1)
            # Si el proceso no termina, simplemente avanza su posición en la cola
            cola_listos.append(cpu)
            cola_listos.remove(cpu)  # Mover el proceso al final de la cola
    else:
        mi_memoria.asignar_cola_listos()



while len(cola_listos) > 0 or len(cola_listos_susp) > 0 or (len(procesos) > 0):
    planificacadorcp()
print(tiempo)
imprimir_pantalla(3)
input("pulse enter para salir")

#comando para generar el ejecutable: pyinstaller --onefile --icon=pig-and-sunglasses-vector.ico simulador.py
#lo crea en la carpeta dist