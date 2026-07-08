from DAO import DAO
from bson.objectid import ObjectId
from os import system

dao = DAO()


def menu():
    system('cls')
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
        
def obtener_siguiente_id(): # para hacer de la base con ID autoincrementable
    documentos = dao.listar({})
    
    id_mayor = 0
    for doc in documentos:
        id_actual = doc['_id']
        if id_actual > id_mayor:
            id_mayor = id_actual
    
    siguiente_id = id_mayor + 1
    return siguiente_id

def pedir_datos_usuario():
    id = obtener_siguiente_id()
    nom = input('INGRESE NOMBRE: ')
    email = input('INGRESE EMAIL: ')
    idioma = input('INGRESE IDIOMA: ')
    dispositivo = input('INGRESE DISPOSITIVO PRINCIPAL: ')
    planes = []   
    print('DEBE INGRESAR AL MENOS 1 DE LOS 3 PLANES')
    for p in range(3):
        while True:
            planes_input = str(input(f'INGRESE PLAN{p+1}: '))
            planes.append(planes_input)  
            if len(planes) == 0:
                print('DEBE INGRESAR AL MENOS UN PLAN')
            else:
                break
        if len(planes_input) == 0:
            break
    pantallas = int(input('INGRESE PANTALLAS ACTIVAS: '))
    costo = int(input('INGRESE COSTO: '))
    meses_inactivo = int(input('INGRESE MESES INACTIVO: '))

    return {
        '_id': id,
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
    
def pedir_datos_usuario_modificar():
    nom = input('INGRESE NOMBRE: ')
    email = input('INGRESE EMAIL: ')
    idioma = input('INGRESE IDIOMA: ')
    dispositivo = input('INGRESE DISPOSITIVO PRINCIPAL: ')
    planes = []   
    print('DEBE INGRESAR AL MENOS 1 DE LOS 3 PLANES')
    for p in range(3):
        while True:
            planes_input = str(input(f'INGRESE PLAN{p+1}: '))
            planes.append(planes_input)  
            if len(planes) == 0:
                print('DEBE INGRESAR AL MENOS UN PLAN')
            else:
                break
        if len(planes_input) == 0:
            break
    pantallas = int(input('INGRESE PANTALLAS ACTIVAS: '))
    costo = int(input('INGRESE COSTO: '))
    meses_inactivo = int(input('INGRESE MESES INACTIVO: '))

    return {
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



def registrar():
    system('cls')
    print('--------------------REGISTRAR--------------------')
    datos = pedir_datos_usuario()
    nuevo_id = dao.registrar(datos)
    print('REGISTRO EXITOSO')
    print('ID GENERADO: ', nuevo_id)
    system('pause')
    menu()


def modificar():
    system('cls')
    print('--------------------MODIFICAR--------------------')
    id_input = int(input('INGRESE ID: '))
    condicion = {'_id': id_input}
    r = list(dao.listar(condicion))
    if len(r) == 0:
        print('ID INVALIDO (no existe en base de datos)')
    else:
        datos = pedir_datos_usuario_modificar()
        r = dao.modificar(id_input, datos)
        if r == 1:
            print('MODIFICACION EXITOSA')
        else:
            print('NO SE ENCONTRO EL REGISTRO')
    system('pause')
    menu()


def eliminar():
    system('cls')
    print('--------------------ELIMINAR--------------------')
    
    id_input = int(input('INGRESE ID: '))
    condicion = {'_id': id_input}
    r = list(dao.listar(condicion))
    if len(r) == 0:
        print('ID INVALIDO (no existe en base de datos)')
    else:
        r = dao.eliminar(id_input)
        print('ELIMINACION EXITOSA')
        
    system('pause')
    menu()



def mostrar_usuario(u):
    config = u.get('configuracion', {})
    susc = u.get('suscripcion', {})
    print('ID:', u.get('_id'))
    print('NOMBRE:', u.get('nombre', '—'))
    # el campo puede llamarse 'email' o 'correo', según las modificaciones del Bloque 1
    print('EMAIL/CORREO:', u.get('email', u.get('correo', '—')))
    print('IDIOMA:', config.get('idioma', '—'))
    # el campo puede llamarse 'dispositivo_principal' o 'pantalla_hogar', según las modificaciones del Bloque 1
    print('DISPOSITIVO:', config.get('dispositivo_principal', config.get('pantalla_hogar', '—')))
    print('PLANES: ')
    for p in susc.get('planes', '—'):
        print('PLAN:', p)
    print('PANTALLAS ACTIVAS:', susc.get('pantallas_activas', '—'))
    print('COSTO:', susc.get('costo', '—'))
    print('MESES INACTIVO:', susc.get('meses_inactivo', '—'))
    print('-----------------------------------')


def listar():
    system('cls')
    print('--------------------LISTAR--------------------')
    lista = dao.listar({})
    for u in lista:
        mostrar_usuario(u)

    system('pause')
    menu()


def buscar():
    system('cls')
    print('--------------------BUSCAR--------------------')
    nom = input('INGRESE NOMBRE (o parte del nombre): ')
    condicion = {'nombre': {'$regex': nom, '$options': 'i'}}
    lista = dao.listar(condicion)
    for u in lista:
        mostrar_usuario(u)

    system('pause')
    menu()


def error():
    print('ERROR EN LA OPCION INGRESADA!')
    print('LA OPCION DEBE DE ESTAR ENTRE 1 Y 6')
    system('pause')
    menu()


def salir():
    print('SALIENDO DEL SISTEMA...')
    dao.cerrarConexion()
    system('pause')


menu()