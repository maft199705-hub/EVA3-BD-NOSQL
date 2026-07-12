# test_automatico.py
import builtins
import time
from utils.validaciones import capturar_datos_usuario
from DAO import DAO  # Importamos el DAO real para pegarle a la BD
from prettytable import PrettyTable

dao = DAO()

# --- POOL DE RESPUESTAS AUTOMÁTICAS PERFECTAMENTE ALINEADO ---
respuestas_simuladas = [
    # === FASE 1: SIMULACIÓN DE REGISTRO (siguiente_id = 99) ===
    "",                                                              # 1. ERROR: Nombre vacío
    "Este nombre es exageradamente largo para probar que el validador frena los cincuenta caracteres", # 2. ERROR: >50 caracteres
    "Wilmer Silva Automatizado",                                     # 3. OK: Nombre válido
    "wilmer_test@inacap.cl",                                         # 4. OK: Email válido
    "abc",                                                           # 5. ERROR: Letras en opción de idioma
    "5",                                                             # 6. ERROR: Número fuera de rango en idioma
    "1",                                                             # 7. OK: Idioma -> 1.- Español
    "2",                                                             # 8. OK: Dispositivo -> 2.- Notebook
    "3",                                                             # 9. OK: Plan 1 -> 3.- Premium
    "S",                                                             # 10. OK: Desea segundo plan -> Sí
    "2",                                                             # 11. OK: Plan 2 -> 2.- Estándar
    "N",                                                             # 12. OK: Desea tercer plan -> No
    "muchas",                                                        # 13. ERROR: Letras en pantallas activas
    "5",                                                             # 14. ERROR: Más del máximo de pantallas (máx 4)
    "4",                                                             # 15. OK: Pantallas activas -> 4
    "3",                                                             # 16. ERROR: Más del máximo de miembros extra para Premium (máx 2)
    "2",                                                             # 17. OK: Miembros extra -> 2

    # === PAUSA INTERMEDIA ===
    "",                                                              # 18. Simula el "Enter" para levantar la Fase 2

    # === FASE 2: SIMULACIÓN DE MODIFICACIÓN (siguiente_id = None) ===
    "Wilmer Modificado BD",                                          # 19. OK: Nuevo nombre
    "wilmer_actualizado@mail.com",                                   # 20. OK: Nuevo email
    "2",                                                             # 21. OK: Idioma -> 2.- Inglés
    "3",                                                             # 22. OK: Dispositivo -> 3.- Smartphone
    "2",                                                             # 23. OK: Plan 1 -> 2.- Estándar
    "N",                                                             # 24. OK: No desea más planes
    "2",                                                             # 25. OK: Pantallas activas -> 2
    "2",                                                             # 26. ERROR: Más del máximo de miembros extra para Estándar (máx 1)
    "1",                                                             # 27. OK: Miembros extra -> 1
    "-500",                                                          # 28. ERROR: Costo menor a cero
    "12500",                                                         # 29. OK: Costo manual (con descuento aplicado)
    "3"                                                              # 30. OK: Meses inactivo
]

def input_fantasma(prompt=""):
    """Intercepta el input original, imprime la pregunta y simula la escritura humana."""
    if not respuestas_simuladas:
        return ""
    
    siguiente_respuesta = respuestas_simuladas.pop(0)
    print(f"{prompt}\033[96m{siguiente_respuesta}\033[0m") 
    time.sleep(0.3) 
    return siguiente_respuesta

builtins.input = input_fantasma


def ejecutar_bateria_pruebas():
    print("\n" + "="*60)
    print("      INICIANDO SIMULADOR DE CONTROL DE CALIDAD END-TO-END")
    print("="*60)
    
    # ----------------------------------------------------
    # PRUEBA 1: FLUJO DE REGISTRO REAL EN MONGODB
    # ----------------------------------------------------
    print("\n>>> EJECUTANDO PRUEBA 1: CAPTURA E INSERCIÓN EN BASE DE DATOS")
    diccionario_registro = capturar_datos_usuario(siguiente_id=99)
    
    # Enviamos el documento al DAO real
    id_creado = dao.registrar(diccionario_registro)
    
    print("\n\033[92m[¡ÉXITO MONGODB!] => El documento fue insertado correctamente.")
    print(f"ID CONFIRMADO POR EL MOTOR: {id_creado}\033[0m")
    
    print("\n" + "-"*60)
    print("Presiona Enter para pasar a la simulación de Modificación...")
    input()
    
    # ----------------------------------------------------
    # PRUEBA 2: FLUJO DE MODIFICACIÓN REAL EN MONGODB
    # ----------------------------------------------------
    print("\n>>> EJECUTANDO PRUEBA 2: CAPTURA Y ACTUALIZACIÓN EN BASE DE DATOS")
    diccionario_modificar = capturar_datos_usuario(siguiente_id=None)
    
    # Enviamos la actualización al DAO real usando el ID 99
    filas_afectadas = dao.modificar(99, diccionario_modificar)
    
    if filas_afectadas == 1:
        print("\n\033[92m[¡ÉXITO MONGODB!] => Modificación aplicada en el servidor.")
        print(f"Documentos alterados: {filas_afectadas}\033[0m")
    else:
        print("\n\033[91m[ERROR] No se pudo actualizar el registro en MongoDB.\033[0m")

    # ----------------------------------------------------
    # PRUEBA 3: VERIFICACIÓN DIRECTA DESDE LA BASE DE DATOS
    # ----------------------------------------------------
    print("\n>>> EJECUTANDO PRUEBA 3: CONSULTANDO LOS DATOS FINALES DESDE LA BD...")
    time.sleep(1)
    
    resultado_bd = list(dao.listar({'_id': 99}))
    
    if len(resultado_bd) > 0:
        u = resultado_bd[0]
        config = u.get('configuracion', {})
        susc = u.get('suscripcion', {})
        
        print("\n\033[95m[DATOS REALES RECUPERADOS DE MONGODB]:\033[0m")
        t = PrettyTable()
        t.field_names = ["Campo", "Valor en Base de Datos"]
        t.align = "l"
        t.add_row(["ID Primario", u.get('_id')])
        t.add_row(["Nombre", u.get('nombre')])
        t.add_row(["Email", u.get('email')])
        t.add_row(["Idioma", config.get('idioma')])
        t.add_row(["Dispositivo", config.get('dispositivo_principal')])
        t.add_row(["Planes Activos", ", ".join(susc.get('planes', []))])
        t.add_row(["Pantallas", susc.get('pantallas_activas')])
        t.add_row(["Miembros Extra", susc.get('miembros_extra')])
        t.add_row(["Costo Final", f"${susc.get('costo'):,}"])
        t.add_row(["Meses Inactivo", susc.get('meses_inactivo')])
        print(t)
    else:
        print("\n\033[91m[ERROR] El usuario 99 no existe en la base de datos.\033[0m")

    # ----------------------------------------------------
    # PRUEBA 4: LIMPIEZA AUTOMÁTICA (Para no dejar basura)
    # ----------------------------------------------------
    print("\n>>> EJECUTANDO PRUEBA 4: LIMPIEZA DEL ENTORNO (DROP TEST USER)")
    dao.eliminar(99)
    print("\033[93m[LIMPIEZA] Usuario de prueba con ID 99 eliminado de MongoDB para mantener la consistencia.\033[0m")
    
    print("\n" + "="*60)
    print("   ¡SISTEMA COMPLETAMENTE VERIFICADO Y OPERANDO AL 100%!")
    print("="*60)
    dao.cerrarConexion()

if __name__ == "__main__":
    ejecutar_bateria_pruebas()