# ==========================================================
# RETO: SISTEMA DE INVENTARIO DE UNA TIENDA
# ==========================================================
# Programa de consola que administra el inventario de una
# tienda pequeña.
#
# DATOS
# - Guarda los productos en una LISTA DE DICCIONARIOS.
# - Cada producto tiene: nombre, precio, cantidad.
#   Ejemplo: {"nombre": "Lapiz", "precio": 5.0, "cantidad": 10}
#
# MENÚ (se repite en un ciclo hasta elegir Salir)
#   1. Agregar producto
#   2. Ver inventario
#   3. Buscar producto
#   4. Vender producto
#   5. Salir
#
# FUNCIONES (una por opción, cada una con una sola tarea)
#   agregar_producto(productos)
#   mostrar_inventario(productos)
#   buscar_producto(productos)
#   vender_producto(productos)
#
# REQUISITOS
# 1. AGREGAR: pide nombre, precio y cantidad.
#    Si el producto ya existe, suma la cantidad en lugar de
#    duplicarlo.
# 2. VER INVENTARIO: muestra todos los productos y, al final,
#    el VALOR TOTAL del inventario (precio x cantidad de cada
#    producto, sumados).
# 3. BUSCAR: busca por nombre sin importar mayúsculas o
#    minúsculas.
# 4. VENDER: pide nombre y cantidad.
#    - Valida que el producto exista.
#    - Valida que haya suficiente stock.
#    - Si todo está bien, descuenta la cantidad y muestra el
#      total de la venta.
# 5. VALIDACIONES: si el usuario escribe letras donde va un
#    número, el programa NO debe romperse (usa try/except).
#
# BONUS
# - Guardar el inventario en un archivo .json para que no se
#   pierda al cerrar el programa.
# - Avisar cuando un producto quede con menos de 3 unidades.
#
# CHECKLIST DE REVISIÓN
# [ ] Funciona sin errores
# [ ] Nombres de variables y funciones claros (snake_case)
# [ ] Cada función tiene una sola responsabilidad
# [ ] Maneja entradas inválidas sin romperse
#
# ESTRUCTURA INICIAL
# ==========================================================

import json

def agregar_producto(productos_temp):

    while True:
        producto_temp = input("Ingresa un producto: ").strip()
        if producto_temp:
            break
        print("Debes ingresar un nombre al producto.")
    #no hay continue por que el continue solo sirve para saltarte lo que queda del ciclo
    while True:
        try:
            precio_temp = float(input("Ingresa el precio del producto: "))
        except ValueError:
            print("Ingresa un número válido.")
            continue

        if precio_temp <= 0:
            print("El precio debe ser mayor a 0.")
            continue

        break

    while True:
            try:
                cantidad_temp = int(input("Ingresa la cantidad del producto: "))
            except ValueError:
                print("Ingresa un número entero.")
                continue

            if cantidad_temp <= 0:
                    print("La cantidad debe ser mayor a 0.")
                    continue
            break

    for producto in productos_temp: 
        if producto["nombre"].lower() == producto_temp.lower():
            print("El producto ya se encuentra inventariado")
            print("Sumando producto al inventario")
            producto["cantidad"] += cantidad_temp
            break

    else:
        productos_temp.append({
            "nombre": producto_temp,
            "precio": precio_temp,
            "cantidad": cantidad_temp
        })



def mostrar_inventario(productos):
    if not productos:
        print("El inventario está vacío.")
        return                                      
# Qué hace return solo return sin ningún valor significa: "sal de la función ahora mismo y no devuelvas nada útil". Python salta directo al lugar donde llamaste a la función y no ejecuta ninguna línea más de ella. Es parecido a break, pero para funciones
    valor_total = 0

    for producto in productos:
        print(f"{producto['nombre']} - Precio: ${producto['precio']:.2f} - Cantidad: {producto['cantidad']}")
        valor_total += producto["precio"] * producto["cantidad"]

    print(f"Valor total del inventario: ${valor_total:.2f}")


def buscar_producto(productos):
    # Ciclo principal: se repite mientras el usuario quiera seguir buscando
    while True:
        nombre = input("Nombre del producto: ").strip()

        # Recorre la lista ficha por ficha
        for producto in productos:
            if producto["nombre"].lower() == nombre.lower():
                print(f"Producto encontrado: {producto['nombre']}, "
                      f"Precio: ${producto['precio']:.2f}, "
                      f"Cantidad: {producto['cantidad']}")
                break  # lo encontró: sale del for y el else NO se ejecuta
        else:
            # Solo corre si el for terminó sin hacer break (no lo encontró)
            print("Producto no encontrado")

        # Mini-ciclo: repite la pregunta hasta que la respuesta sea "s" o "n"
        while True:
            otra = input("¿Buscar otro producto? (s/n): ").strip().lower()
            if otra in ("s", "n"): # forma corta de escribir if otra == "s" or otra == "n":
                break  # respuesta válida: sale solo del mini-ciclo
            print("Ingresa solo s o n")

        # Fuera del mini-ciclo: decide si se termina la búsqueda
        if otra == "n":
            break  # sale del ciclo principal
"""
Mini-ciclo: se asegura de que solo escriba "s" o "n". Con cualquiera de las dos hace break y sale de ese while.
El if siguiente: revisa la respuesta. Si es "n", hace break del ciclo principal y termina la búsqueda.
Si fue "s": no hay break, y el ciclo principal da otra vuelta para buscar otro producto.
"""

def vender_producto(productos):
    while True:
        producto_a_vender = input("Ingresa el producto que deseas vender: ").strip()

        for producto in productos:
            if producto["nombre"].lower() == producto_a_vender.lower():
                while True:
                    try:
                        cantidad_a_vender = int(input("Ingresa cantidad a vender: "))
                    except ValueError:
                        print("Ingresa cantidad exacta")
                        continue

                    if cantidad_a_vender <= 0:
                        print("la cantidad debe ser mayor a 0")
                        continue

                    break

                if cantidad_a_vender > producto["cantidad"]:
                    print(f"Stock insuficiente. Disponible: {producto['cantidad']}")
                else:
                    producto["cantidad"] -= cantidad_a_vender
                    total_venta = producto["precio"] * cantidad_a_vender
                    print(f"Venta realizada. Total: ${total_venta:.2f}")
                break
        else:
            print("Producto no encontrado.")

        # Mini-ciclo: solo valida que la respuesta sea "s" o "n"
        while True:
            otra = input("¿Vender otro producto? (s/n): ").strip().lower()
            if otra in ("s", "n"):
                break
            print("Ingresa solo s o n")

        # Fuera del mini-ciclo: decide si se termina
        if otra == "n":
            break

def guardar_inventario(productos): 
    with open("inventario.json", "w", encoding="utf-8") as archivo: 
        json.dump(productos, archivo, indent=4, ensure_ascii=False)

    
def cargar_inventario():
    try:
        with open("inventario.json", "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        return []

productos = cargar_inventario()
while True:
    try:
        print("\n--- MENÚ ---")
        print("1. Agregar producto")
        print("2. Ver inventario")
        print("3. Buscar producto")
        print("4. Vender producto")
        print("5. Salir")
        entrada = int(input("Bienvenido a nuestro almacén: "))
        
    except ValueError: 
        print("Ingresa una opcion del 1 - 5")
        continue
    if entrada == 1:
        agregar_producto(productos)
        guardar_inventario(productos)
    elif entrada == 2: 
            
            mostrar_inventario(productos)
    elif entrada == 3: 
            buscar_producto(productos)
    elif entrada == 4:
        vender_producto(productos)
        guardar_inventario(productos)
    elif entrada == 5:
            print("Guardando inventario en 'inventario.json'...")
            guardar_inventario(productos)
            print("Gracias. Vuelva pronto.")
            break
    else: 
        print("Opcion no valida")


