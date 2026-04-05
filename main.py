import xmlrpc.client
import os
from dotenv import load_dotenv

# ============================================================
# CARGA DE VARIABLES DE ENTORNO
# La contraseña la almacena un archivo no visible que github ignora
# ============================================================

load_dotenv()

URL      = "https://demo28.odoo.com"
DB       = "demo28"
USERNAME = "fernandoaguirrefta@gmail.com"
PASSWORD = os.getenv("ODOO_PASSWORD")  # Lee la contraseña del archivo .env

# ============================================================
# AUTENTICACIÓN
# Odoo usa dos "puertas de entrada" para su API:
# - /xmlrpc/2/common  -> para autenticarse (obtener uid)
# - /xmlrpc/2/object  -> para hacer operaciones (CRUD)
# ============================================================

common = xmlrpc.client.ServerProxy(f"{URL}/xmlrpc/2/common")
uid = common.authenticate(DB, USERNAME, PASSWORD, {})
models = xmlrpc.client.ServerProxy(f"{URL}/xmlrpc/2/object")

if not uid:
    print("Error de autenticacion. Verifica tus credenciales.")
    exit()

print(f"Autenticado correctamente. UID del usuario: {uid}")

# ============================================================
# LISTAR CONTACTOS
# 'res.partner' es el modelo interno de Odoo para contactos.
# 'search_read' combina busqueda y lectura en una sola llamada.
# ============================================================

def listar_contactos():
    contactos = models.execute_kw(
        DB, uid, PASSWORD,
        'res.partner',
        'search_read',
        [[]],
        {'fields': ['name', 'email', 'phone'], 'limit': 10}
    )
    print("\nLista de contactos:")
    print("-" * 40)
    for c in contactos:
        print(f"  ID      : {c['id']}")
        print(f"  Nombre  : {c['name']}")
        print(f"  Email   : {c.get('email') or 'Sin email'}")
        print(f"  Telefono: {c.get('phone') or 'Sin telefono'}")
        print("-" * 40)

# ============================================================
# CREAR CONTACTO
# 'create' recibe un diccionario con los datos del nuevo
# registro y regresa el ID asignado por Odoo.
# ============================================================

def crear_contacto():
    print("\nNuevo contacto")
    nombre   = input("  Nombre   : ")
    email    = input("  Email    : ")
    telefono = input("  Telefono : ")

    nuevo_id = models.execute_kw(
        DB, uid, PASSWORD,
        'res.partner',
        'create',
        [{'name': nombre, 'email': email, 'phone': telefono}]
    )
    print(f"\nContacto '{nombre}' creado con ID: {nuevo_id}")

# ============================================================
# ACTUALIZAR CONTACTO
# 'write' recibe la lista de IDs a modificar y un diccionario
# con solo los campos que quieres cambiar.
# ============================================================

def actualizar_contacto():
    listar_contactos()
    id_contacto = int(input("\n  ID del contacto a actualizar: "))
    print("  Deja en blanco los campos que no quieras cambiar.")
    nombre   = input("  Nuevo nombre   : ")
    email    = input("  Nuevo email    : ")
    telefono = input("  Nuevo telefono : ")

    # Solo enviamos los campos que el usuario lleno
    datos = {}
    if nombre:   datos['name']  = nombre
    if email:    datos['email'] = email
    if telefono: datos['phone'] = telefono

    if datos:
        models.execute_kw(
            DB, uid, PASSWORD,
            'res.partner',
            'write',
            [[id_contacto], datos]
        )
        print(f"\nContacto ID {id_contacto} actualizado correctamente.")
    else:
        print("\nNo se modifico nada.")

# ============================================================
# ELIMINAR CONTACTO
# 'unlink' elimina permanentemente el registro con el ID dado.
# ============================================================

def eliminar_contacto():
    listar_contactos()
    id_contacto = int(input("\n  ID del contacto a eliminar: "))
    confirmar = input(f"  Seguro que quieres eliminar el ID {id_contacto}? (s/n): ")

    if confirmar.lower() == 's':
        models.execute_kw(
            DB, uid, PASSWORD,
            'res.partner',
            'unlink',
            [[id_contacto]]
        )
        print(f"\nContacto ID {id_contacto} eliminado correctamente.")
    else:
        print("\nOperacion cancelada.")

# ============================================================
# MENU PRINCIPAL
# Bucle que mantiene el programa corriendo hasta que
# el usuario elija salir. Cada opcion llama su funcion.
# ============================================================

def menu():
    while True:
        print("\n" + "=" * 40)
        print("   Odoo API Demo - Gestion de Contactos")
        print("=" * 40)
        print("  1. Ver contactos")
        print("  2. Crear contacto")
        print("  3. Actualizar contacto")
        print("  4. Eliminar contacto")
        print("  5. Salir")
        print("=" * 40)

        opcion = input("  Elige una opcion: ")

        if opcion == '1':
            listar_contactos()
        elif opcion == '2':
            crear_contacto()
        elif opcion == '3':
            actualizar_contacto()
        elif opcion == '4':
            eliminar_contacto()
        elif opcion == '5':
            print("\nHasta luego.\n")
            break
        else:
            print("\nOpcion no valida. Intenta de nuevo.")

# Punto de entrada del programa
menu()