from DAO import DAO
from utils.validaciones import capturar_datos_usuario, limpiar_pantalla, pausar_pantalla
from prettytable import PrettyTable
import os

dao = DAO()

def menu():
    limpiar_pantalla()
    print('--------------------MENU--------------------')
    print('1.- REGISTRAR')
    print('2.- MODIFICAR')
    print('3.- ELIMINAR')
    print('4.- LISTAR')
    print('5.- BUSCAR')
    print('6.- SALIR')

    op = int(input('INGRESE UNA OPCION: '))

    if op == 1:
        registrar()
    elif op == 2:
        modificar()
    elif op == 3:
        eliminar()
    elif op == 4:
        listar()
    elif op == 5:
        buscar()
    elif op == 6:
        salir()
    else:
        error()
        
def obtener_siguiente_id():
    """Genera un ID entero autoincrementable consultando la base de datos."""
    documentos = dao.listar({})
    id_mayor = 0
    for doc in documentos:
        id_actual = doc['_id']
        if id_actual > id_mayor:
            id_mayor = id_actual
    
    return id_mayor + 1

def registrar():
    limpiar_pantalla()
    print('--------------------REGISTRAR--------------------')
    siguiente_id = obtener_siguiente_id()
    datos = capturar_datos_usuario(siguiente_id)
    
    nuevo_id = dao.registrar(datos)
    print('REGISTRO EXITOSO')
    print('ID GENERADO: ', nuevo_id)
    pausar_pantalla()
    menu()

def modificar():
    limpiar_pantalla()
    print('--------------------MODIFICAR--------------------')
    id_input = int(input('INGRESE ID: '))
    condicion = {'_id': id_input}
    r = list(dao.listar(condicion))
    
    if len(r) == 0:
        print('ID INVALIDO (no existe en base de datos)')
    else:
        datos = capturar_datos_usuario()
        r = dao.modificar(id_input, datos)
        if r == 1:
            print('MODIFICACION EXITOSA')
        else:
            print('NO SE ENCONTRO EL REGISTRO')
            
    pausar_pantalla()
    menu()

def eliminar():
    limpiar_pantalla()
    print('--------------------ELIMINAR--------------------')
    id_input = int(input('INGRESE ID: '))
    condicion = {'_id': id_input}
    r = list(dao.listar(condicion))
    
    if len(r) == 0:
        print('ID INVALIDO (no existe en base de datos)')
    else:
        r = dao.eliminar(id_input)
        print('ELIMINACION EXITOSA')
        
    pausar_pantalla()
    menu()

def mostrar_usuario(u):
    """Muestra un único usuario en formato de tabla individual (para mantener compatibilidad)."""
    config = u.get('configuracion', {})
    susc = u.get('suscripcion', {})
    
    t = PrettyTable()
    t.field_names = ["Campo", "Valor"]
    t.align["Campo"] = "l"
    t.align["Valor"] = "l"
    
    t.add_row(["ID", u.get('_id')])
    t.add_row(["NOMBRE", u.get('nombre', '—')])
    t.add_row(["EMAIL/CORREO", u.get('email', u.get('correo', '—'))])
    t.add_row(["IDIOMA", config.get('idioma', '—')])
    t.add_row(["DISPOSITIVO", config.get('dispositivo_principal', '—')])
    t.add_row(["PLANES", ", ".join(susc.get('planes', []))])
    t.add_row(["PANTALLAS ACTIVAS", susc.get('pantallas_activas', '—')])
    t.add_row(["COSTO", f"${susc.get('costo', 0):,}"])
    t.add_row(["MESES INACTIVO", susc.get('meses_inactivo', '—')])
    print(t)

def listar():
    limpiar_pantalla()
    print('--------------------LISTAR TOTAL DE USUARIOS--------------------')
    lista = dao.listar({})
    
    # Construcción de la tabla tabular unificada
    t = PrettyTable()
    t.field_names = ["ID", "Nombre", "Email/Correo", "Idioma", "Dispositivo", "Planes", "Pantallas", "Costo", "Inactivo (Meses)"]
    
    # Alineación estética de las columnas
    t.align["Nombre"] = "l"
    t.align["Email/Correo"] = "l"
    t.align["Costo"] = "r"
    
    for u in lista:
        config = u.get('configuracion', {})
        susc = u.get('suscripcion', {})
        planes_str = ", ".join(susc.get('planes', []))
        costo_formateado = f"${susc.get('costo', 0):,}"
        
        t.add_row([
            u.get('_id'),
            u.get('nombre', '—'),
            u.get('email', u.get('correo', '—')),
            config.get('idioma', '—'),
            config.get('dispositivo_principal', '—'),
            planes_str,
            susc.get('pantallas_activas', '—'),
            costo_formateado,
            susc.get('meses_inactivo', '—')
        ])
        
    print(t)
    pausar_pantalla()
    menu()

def buscar():
    limpiar_pantalla()
    print('--------------------BUSCAR--------------------')
    nom = input('INGRESE NOMBRE (o parte del nombre): ')
    condicion = {'nombre': {'$regex': nom, '$options': 'i'}}
    lista = dao.listar(condicion)
    
    t = PrettyTable()
    t.field_names = ["ID", "Nombre", "Email/Correo", "Idioma", "Dispositivo", "Planes", "Pantallas", "Costo", "Inactivo (Meses)"]
    t.align["Nombre"] = "l"
    t.align["Email/Correo"] = "l"
    t.align["Costo"] = "r"
    
    encuentros = 0
    for u in lista:
        encuentros += 1
        config = u.get('configuracion', {})
        susc = u.get('suscripcion', {})
        planes_str = ", ".join(susc.get('planes', []))
        costo_formateado = f"${susc.get('costo', 0):,}"
        
        t.add_row([
            u.get('_id'),
            u.get('nombre', '—'),
            u.get('email', u.get('correo', '—')),
            config.get('idioma', '—'),
            config.get('dispositivo_principal', '—'),
            planes_str,
            susc.get('pantallas_activas', '—'),
            costo_formateado,
            susc.get('meses_inactivo', '—')
        ])
    
    if encuentros == 0:
        print("No se encontraron usuarios que coincidan con la búsqueda.")
    else:
        print(t)
        
    pausar_pantalla()
    menu()

def error():
    print('ERROR EN LA OPCION INGRESADA!')
    print('LA OPCION DEBE DE ESTAR ENTRE 1 Y 6')
    pausar_pantalla()
    menu()

def salir():
    print('SALIENDO DEL SISTEMA...')
    dao.cerrarConexion()
    pausar_pantalla()

menu()