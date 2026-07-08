from DAO import DAO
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
    
def registrar():
    system('cls')
    print('--------------------REGISTRAR--------------------')
    id = input('INGRESE ID: ')
    nom = input('INGRESE NOMBRE: ')
    mar = input('INGRESE MARCA: ')
    ori = input('INGRESE ORIGEN: ')
    pre = input('INGRESE PRECIO: ') 
    
    datos = {'_id':id, 'nombre':nom, 'detalle':{'marca':mar, 'origen':ori, 'precio':pre}}
    r = dao.registrar(datos)
    print('REGISTRO EXITOSO')
    system('pause')
    menu()
    

def modificar():
    system('cls')
    print('--------------------MODIFICAR--------------------')
    id = input('INGRESE ID:')
    nom = input('INGRESE NOMBRE: ')
    mar = input('INGRESE MARCA: ')
    ori = input('INGRESE ORIGEN: ')
    pre = input('INGRESE PRECIO: ')
    
    datos = {'_id':id, 'nombre':nom, 'detalle':{'marca':mar, 'origen':ori, 'precio':pre}}
    r = dao.modificar(id, datos)
    if r == 1:
        print('MODIFICACION EXITOSA')
    else: 
        print('NO SE ENCONTRO EL REGISTRO')
    system('pause')
    menu()

def eliminar():
    system('cls')
    print('--------------------ELIMINAR--------------------')
    id = input('INGRESE ID: ')
    r = dao.eliminar(id)
    if r == 1:
        print('ELIMINACION EXITOSA')
    else:
        print('NO SE ENCONTRO EL REGISTRO')
    system('pause')
    menu()

def listar():
    system('cls')
    print('--------------------LISTAR--------------------')
    lista = dao.listar({})
    for p in lista:
        print('ID:', p['_id'])
        print('NOMBRE:', p['nombre'])
        print('MARCA:', p['detalle']['marca'])
        print('ORIGEN:', p['detalle']['origen'])
        print('PRECIO:', p['detalle']['precio'])
        print('-----------------------------------')
        
    system('pause')
    menu()

def buscar():
    system('cls')
    print('--------------------BUSCAR--------------------')
    mar = input('INGRESE MARCA: ')
    condicion = {'detalle.marca': mar}
    lista = dao.listar(condicion)
    for p in lista:
        print('ID:', p['_id'])
        print('NOMBRE:', p['nombre'])
        print('MARCA:', p['detalle']['marca'])
        print('ORIGEN:', p['detalle']['origen'])
        print('PRECIO:', p['detalle']['precio'])
        print('-----------------------------------')
        
    system('pause')
    menu()

def error():
    print('ERROR EN LA OPCION INGRESADA!')
    print('LA OPCION DEBE DE ESTAR ENTRE 1 Y 6')
    system('pause')
    menu()

def salir():
    print('SALIENDO DEL SISTEMA...')
    system('pause')

menu()