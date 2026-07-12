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
    """Muestra las opciones numeradas y obliga al usuario a elegir por su índice."""
    while True:
        print("\nOPCIONES DISPONIBLES:")
        for i in range(len(opciones_validas)):
            print(f"  {i + 1}.- {opciones_validas[i]}")
        
        try:
            seleccion = int(input(f"\n{mensaje}"))
            # Valida que el número calce con el rango de la lista
            if 1 <= seleccion <= len(opciones_validas):
                return opciones_validas[seleccion - 1]
            else:
                print(f"ERROR: Debe ingresar un número entre 1 y {len(opciones_validas)}.")
        except ValueError:
            print("ERROR: Debe ingresar un número entero válido (solo dígitos).")


def capturar_datos_usuario(siguiente_id=None):
    """Centraliza la captura y validación de todo el formulario de usuario."""
    print("\n================================================")
    print("           FORMULARIO DE USUARIO")
    print("================================================")
    
    # 1. Datos de identificación básica
    print("\n--- DATOS DE IDENTIFICACIÓN ---")
    nom = validar_texto("INGRESE NOMBRE: ")
    email = validar_texto("INGRESE EMAIL: ")
    
    # 2. Configuración de opciones fijas con selección numérica
    print("\n--- CONFIGURACIÓN DE CUENTA ---")
    idiomas_validos = ["Español", "Inglés", "Portugués"]
    idioma = seleccionar_opcion("SELECCIONE IDIOMA (Número): ", idiomas_validos)
    
    dispositivos_validos = ["Smart TV", "Notebook", "Smartphone", "Tablet", "Console"]
    dispositivo = seleccionar_opcion("SELECCIONE DISPOSITIVO PRINCIPAL (Número): ", dispositivos_validos)
    
    # 3. Selección dinámica de planes (Mínimo 1, Máximo 3)
    planes = []
    planes_validos = ["Básico", "Estándar", "Premium"]
    print("\n--- SELECCIÓN DE PLANES (MÍNIMO 1) ---")
    
    p1 = seleccionar_opcion("SELECCIONE PLAN 1 (Número): ", planes_validos)
    planes.append(p1)
    
    opc2 = input("\n¿DESEA AGREGAR UN SEGUNDO PLAN? (S/N): ").strip().upper()
    if opc2 == "S":
        p2 = seleccionar_opcion("SELECCIONE PLAN 2 (Número): ", planes_validos)
        if p2 not in planes:
            planes.append(p2)
            
            opc3 = input("\n¿DESEA AGREGAR UN TERCER PLAN? (S/N): ").strip().upper()
            if opc3 == "S":
                p3 = seleccionar_opcion("SELECCIONE PLAN 3 (Número): ", planes_validos)
                if p3 not in planes:
                    planes.append(p3)

    print("\n--- DETALLES DE SUSCRIPCIÓN ---")
    pantallas = validar_numero("INGRESE PANTALLAS ACTIVAS: ", valor_maximo=4)
    
    # Validación de miembros extra según restricciones del Plan Principal
    plan_principal = planes[0]
    if plan_principal == "Básico":
        miembros_extra = 0
        print("MIEMBROS EXTRA: 0 (El plan Básico no permite miembros adicionales)")
    elif plan_principal == "Estándar":
        miembros_extra = validar_numero("INGRESE MIEMBROS EXTRA (Máximo 1): ", valor_maximo=1)
    else:  # Premium
        miembros_extra = validar_numero("INGRESE MIEMBROS EXTRA (Máximo 2): ", valor_maximo=2)
    
    # 4. Reglas de negocio condicionales: Registrar/Modificar
    if siguiente_id is not None:
        # REGISTRAR: Costo automático (base + miembros extra) y meses inactivo en 0
        valores_pantalla = {
            "Básico": 5490,
            "Estándar": 4160,
            "Premium": 2673
        }
        costo = (valores_pantalla[plan_principal] * pantallas) + (miembros_extra * 2990)
        print(f"COSTO CALCULADO: ${costo:,} (Plan {plan_principal} x {pantallas} Pantallas + {miembros_extra} Miembro(s) Extra)")
        
        meses_inactivo = 0
        print("MESES INACTIVO: 0 (Asignado por registro nuevo)")
    else:
        # MODIFICAR: Apertura de datos manual para rebajas o registros históricos
        costo = validar_numero("INGRESE COSTO (Permite modificaciones/descuentos): ", valor_minimo=0)
        meses_inactivo = validar_numero("INGRESE MESES INACTIVO: ")
        
    print("\n================================================")
    
    # 5. Diccionario estructurado en 2 niveles para MongoDB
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
            'miembros_extra': miembros_extra,
            'costo': costo,
            'meses_inactivo': meses_inactivo
        }
    }
    
    if siguiente_id is not None:
        dict_usuario['_id'] = siguiente_id
        
    return dict_usuario

def limpiar_pantalla():
    """Limpia la terminal de forma compatible con Windows, Mac y Linux."""
    os.system('cls' if os.name == 'nt' else 'clear')


def pausar_pantalla():
    """Detiene la pantalla de forma multiplataforma sin depender de comandos de sistema."""
    input("Presione una tecla para continuar . . .")