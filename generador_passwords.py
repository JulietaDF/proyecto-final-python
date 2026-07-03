import secrets
import string
import sys

# Defino el diccionario maestro con el listado de caracteres posibles.
diccionario = {
  'letras': string.ascii_letters, #Esta librería nos evita escribir a mano "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
  'numeros': string.digits,
  'caracteres': string.punctuation
}

while True:
    # 1. Armo los print para que quede como la imagen de referencia.
    print("\n▼-------------------- W e l c o m e --------------------▼")
    print("\n        Generador de Contraseñas V0.1\n")
    print("•»-------------------(••)-------------------«•\n")
    print("Seleccione una de las siguientes opciones:\n")
    print("   » 1. Generar contraseña solo de Letras.")
    print("   » 2. Generar contraseña solo de números.")
    print("   » 3. Generar contraseña Letras y Números.")
    print("   » 4. Generar contraseña Letras , Números y Caracteres.")
    print("   » 0. Salir.\n")
    
    opcion = input("   ► Escriba la opcion seleccionada: ").strip()

    # 2. Condición de salida
    if opcion == '0':
        print("\nCerrando el generador...")
        sys.exit() # sys.exit() cierra el programa por completo de forma limpia

    # 3. Valido que haya elegido una opción correcta del 1 al 4
    if opcion in ['1', '2', '3', '4']:
        
        # Pido el largo de la contraseña ya que no puede ser hardcodeado.
        while True:
            largo_str = input("\nIngrese el largo deseado para la contraseña: ").strip()
            if largo_str.isdigit() and int(largo_str) > 0:
                largo_password = int(largo_str)
                break
            else:
                print("Error: Por favor ingrese un número entero positivo.")

        # 4. Armo el listado de caracteres permitidos según la opción
        if opcion == '1':
            caracteres_permitidos = diccionario['letras']
        elif opcion == '2':
            caracteres_permitidos = diccionario['numeros']
        elif opcion == '3':
            caracteres_permitidos = diccionario['letras'] + diccionario['numeros']
        elif opcion == '4':
            caracteres_permitidos = diccionario['letras'] + diccionario['numeros'] + diccionario['caracteres']

        # 5. Generamos la contraseña
        # Se usa "".join() para ejecutar un bucle for en una sola línea, y se usa _ porque en este caso no interesa la variable numérica.
        # Se lee como: elegí un caracter al azar, repetí esto N veces, y pegá todos los resultados juntos sin espacios "" en el medio
        password = "".join(secrets.choice(caracteres_permitidos) for _ in range(largo_password))
        
        print("\n" + "="*50)
        print(f"  Contraseña generada: {password}")
        print("="*50)
        
        # Una pausa para que el usuario pueda ver su contraseña antes de limpiar la consola
        input("\nPresione Enter para volver al menú principal...")

    else:
        print("\nError: Opción inválida. Seleccione un número del 0 al 4.")