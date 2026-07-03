import random
import json # Librería para manejar archivos físicos y que no queden solo en memoria.

ARCHIVO_TICKETS = "tickets.json"

# --- 1. CARGA INICIAL DEL ARCHIVO FÍSICO ---
# Intento abrir el archivo físico para cargar los tickets que ya existan.
# Si el archivo aún no existe (porque es la primera vez que se abre el programa), tomo el error (FileNotFoundError) y creo un diccionario vacío.

try:
    with open(ARCHIVO_TICKETS, "r") as archivo:
        base_datos_tickets = json.load(archivo)
except FileNotFoundError:
    base_datos_tickets = {}

def generar_ticket():
    while True:
        print("\nIngrese los datos para generar un nuevo Ticket")
        nombre = input("Ingrese su nombre: ").title().strip()
        sector = input("Ingrese el sector: ").title().strip()
        asunto = input("Ingrese el asunto: ").capitalize().strip()
        problema = input("Ingrese el problema: ").capitalize().strip()
        
        while True:
            # Lo convierto a texto porque los archivos JSON solo aceptan texto como Claves, no números enteros.
            nro_ticket = str(random.randint(1000, 9999))
            if nro_ticket not in base_datos_tickets:
                break
                
        # Agrego el ticket al diccionario en memoria
        base_datos_tickets[nro_ticket] = {
            "nombre": nombre,
            "sector": sector,
            "asunto": asunto,
            "problema": problema
        }
        
        # --- 2. GUARDADO EN EL ARCHIVO FÍSICO ---
        # Abro el archivo en modo escritura ("w" de write) y volcamos los datos.
        with open(ARCHIVO_TICKETS, "w") as archivo:
            json.dump(base_datos_tickets, archivo, indent=4)
        
        print("\n==================================================")
        print("        Se generó el siguiente Ticket")
        print("==================================================")
        print(f"    Su nombre: {nombre}      N°Ticket: {nro_ticket}")
        print(f"    Sector: {sector}")
        print(f"    Asunto: {asunto}\n")
        print(f"    Problema: {problema}\n")
        print("        Por favor, recuerde su número de Ticket")
        print("==================================================")
        
        while True:
            opcion = input("\nDesea generar un nuevo Ticket? (s/n): ").lower().strip()
            if opcion in ['s', 'n']:
                break
            print("Por favor, ingrese 's' para Sí o 'n' para No.")
            
        if opcion == 'n':
            break 

def leer_ticket():
    while True:
        print("\n--- LEER UN TICKET ---")
        nro_buscado = input("Ingrese el número de ticket a buscar: ").strip()
        
        if nro_buscado.isdigit():
            if nro_buscado in base_datos_tickets:
                ticket = base_datos_tickets[nro_buscado]
                
                print("\n==================================================")
                print("                Ticket Encontrado")
                print("==================================================")
                print(f"    Su nombre: {ticket['nombre']}      N°Ticket: {nro_buscado}")
                print(f"    Sector: {ticket['sector']}")
                print(f"    Asunto: {ticket['asunto']}\n")
                print(f"    Problema: {ticket['problema']}")
                print("==================================================")
            else:
                print(f"\nError: No existe ningún ticket con el número {nro_buscado}.")
        else:
            print("Error: El número debe contener solo dígitos.")
            
        while True:
            opcion = input("\nDesea leer otro Ticket? (s/n): ").lower().strip()
            if opcion in ['s', 'n']:
                break
            print("Por favor, ingrese 's' para Sí o 'n' para No.")
            
        if opcion == 'n':
            break

# --- PROGRAMA PRINCIPAL ---
while True:
    print("\nHola bienvenido al sistema de Tickets\n")
    print("1 - Generar un Nuevo Ticket")
    print("2 - Leer un Ticket")
    print("3 - Salir")
    
    seleccion = input("Seleccione: ").strip()
    
    if seleccion == "1":
        generar_ticket()
    elif seleccion == "2":
        leer_ticket()
    elif seleccion == "3":
        confirmacion = input("¿Está seguro que desea salir del sistema? (s/n): ").lower().strip()
        if confirmacion == 's':
            print("Cerrando el sistema.")
            break
    else:
        print("Opción inválida. Por favor, seleccione 1, 2 o 3.")