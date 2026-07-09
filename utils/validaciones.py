import os

def validar_texto(mensaje, limite_max=50):
    """Solicita un texto, asegura que no esté vacío y controla el límite de caracteres."""
    while True:
        entrada = input(mensaje).strip()
        
        if entrada == "":
            print("ERROR: El campo no puede quedar vacío.")
        elif len(entrada) > limite_max:
            print(f"ERROR: El texto es demasiado largo (máximo {limite_max} caracteres).")
        else:
            return entrada

def validar_numero(mensaje, valor_minimo=0, valor_maximo=None):
    """Solicita un número entero y valida que cumpla con el rango permitido."""
    while True:
        try:
            valor = int(input(mensaje))
            
            if valor < valor_minimo:
                print(f"ERROR: El valor no puede ser menor a {valor_minimo}.")
            elif valor_maximo is not None and valor > valor_maximo:
                print(f"ERROR: El valor no puede ser mayor a {valor_maximo}.")
            else:
                return valor
                
        except ValueError:
            print("ERROR: Debe ingresar un número entero válido (solo dígitos).")

def seleccionar_opcion(mensaje, opciones_validas):
    """Obliga al usuario a ingresar una opción que esté dentro de la lista permitida."""
    while True:
        print(f"OPCIONES: {', '.join(opciones_validas)}")
        entrada = input(mensaje).strip()
        
        if entrada in opciones_validas:
            return entrada
        else:
            print("ERROR: La opción ingresada no es válida. Intente nuevamente.")

def capturar_datos_usuario(siguiente_id=None):
    """Centraliza la captura y validación de todo el formulario de usuario."""
    # 1. Campos de texto libre obligatorios
    nom = validar_texto("INGRESE NOMBRE: ")
    email = validar_texto("INGRESE EMAIL: ")
    
    # 2. Campos con opciones fijas predefinidas
    idiomas_validos = ["Español", "Inglés", "Portugués"]
    idioma = seleccionar_opcion("INGRESE IDIOMA: ", idiomas_validos)
    
    dispositivos_validos = ["Smart TV", "Notebook", "Smartphone", "Tablet", "Console"]
    dispositivo = seleccionar_opcion("INGRESE DISPOSITIVO PRINCIPAL: ", dispositivos_validos)
    
    # 3. Lógica limpia para el ingreso de hasta 3 planes (Mínimo 1)
    planes = []
    planes_validos = ["Básico", "Estándar", "Premium"]
    print("\n--- SELECCIÓN DE PLANES (MÍNIMO 1) ---")
    
    # El primer plan siempre es obligatorio
    p1 = seleccionar_opcion("INGRESE PLAN 1: ", planes_validos)
    planes.append(p1)
    
    # Segundos y terceros planes condicionales con un S/N
    opc2 = input("¿DESEA AGREGAR UN SEGUNDO PLAN? (S/N): ").strip().upper()
    if opc2 == "S":
        p2 = seleccionar_opcion("INGRESE PLAN 2: ", planes_validos)
        if p2 not in planes:
            planes.append(p2)
            
            opc3 = input("¿DESEA AGREGAR UN TERCER PLAN? (S/N): ").strip().upper()
            if opc3 == "S":
                p3 = seleccionar_opcion("INGRESE PLAN 3: ", planes_validos)
                if p3 not in planes:
                    planes.append(p3)

    print("--------------------------------------\n")
    
    # 4. Campos numéricos validados
    pantallas = validar_numero("INGRESE PANTALLAS ACTIVAS: ", valor_maximo=4)
    costo = validar_numero("INGRESE COSTO: ", valor_minimo=5490)
    meses_inactivo = validar_numero("INGRESE MESES INACTIVO: ")
    
    # 5. Construcción del diccionario estructurado para MongoDB
    dict_usuario = {
        'nombre': nom,
        'email': email,
        'configuracion': {
            'idioma': idioma,
            'dispositivo_principal': dispositivo
        },
        'suscripcion': {
            'planes': planes,
            'pantallas_activas': pantallas,
            'costo': costo,
            'meses_inactivo': meses_inactivo
        }
    }
    
    # Si le pasamos un ID, lo agrega (sirve para registrar nuevos usuarios)
    # Si no le pasamos nada, no lo incluye (sirve para modificar sin alterar el ID existente)
    if siguiente_id is not None:
        dict_usuario['_id'] = siguiente_id
        
    return dict_usuario

def limpiar_pantalla():
    """Limpia la terminal de forma compatible con Windows, Mac y Linux."""
    os.system('cls' if os.name == 'nt' else 'clear')


def pausar_pantalla():
    """Detiene la pantalla de forma multiplataforma sin depender de comandos de sistema."""
    input("Presione una tecla para continuar . . .")