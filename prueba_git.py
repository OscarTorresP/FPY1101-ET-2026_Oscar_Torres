def eliminar_hechizo(codigo,hechizos,reservas):
    if buscar_codigo(codigo,reservas):
        del hechizos[codigo]
        del reservas[codigo]
        return True
    return False
def agregar_hechizo(nuevo_codigo, nuevo_nombre, escuela, poder, rareza, es_prohibido, nuevo_creador, precio_inicial, stock, hechizos, reservas):
        if not buscar_codigo(nuevo_codigo,reservas):
            hechizos[nuevo_codigo]=[nuevo_nombre,escuela,poder,rareza,es_prohibido,nuevo_creador]
            reservas[nuevo_codigo]=[precio_inicial,stock]
            return True
        return False
def valida_codigo(nuevo_codigo,reservas):
    if not buscar_codigo(nuevo_codigo,reservas):
        vacio=0
        for letra in nuevo_codigo:
            if letra==" ":
                vacio+=1
        if nuevo_codigo!="" and len(nuevo_codigo)!= vacio:
            return True
    return False
def valida_nombre(nuevo_nombre):
    vacio=0
    for letra in nuevo_nombre:
        if letra ==" ":
            vacio+=1
    if nuevo_nombre!="" and len(nuevo_nombre)!=vacio:
        return True
    return False
def valida_escuela(escuela):
    escuelas=["elemental","arcana","oscura"]
    if escuela.lower() in escuelas:
        return True
    return False
def valida_poder(poder):
    try:
        poder=int(poder)
        if poder >0:
            return True
        return False
    except ValueError:
        return False
def valida_rareza(rareza):
    nivel_rareza=["C","R","L"]
    if rareza.upper() in nivel_rareza:
        return True
    return False
def valida_prohibicion(prohibicion):
    if prohibicion.upper() == "S":
        return True
    elif prohibicion.upper() =="N":
        return False
    else:
        return -1
def valida_creador(nuevo_creador):
    vacio=0
    for letra in nuevo_creador:
        if letra ==" ":
            vacio+=1
    if nuevo_creador!="" and len(nuevo_creador)!=vacio:
        return True
    return False
def valida_precio(precio_inicial):
    try:
        precio_inicial=int(precio_inicial)
        if precio_inicial>0:
            return True
        return False
    except ValueError:
        return False
def valida_stock(stock):
    try:
        stock=int(stock)
        if stock>=0:
            return True
        return False
    except ValueError:
        return False
def buscar_codigo(codigo, reservas):
    if codigo in reservas:
        return True
    return False
def actualizar_precio(codigo, nuevo_precio, reservas):
    if buscar_codigo(codigo, reservas):
        for clave, valor in reservas.items():
            if clave.upper()== codigo.upper():
                valor[0]=nuevo_precio
        return True
    return False
def busqueda_precio(minimo, maximo,hechizos, reservas):
    busqueda=[]
    for clave,valor in reservas.items():
        if minimo <= int(valor[0]) <= maximo and int(valor[1])>0:
            busqueda.append(f"{hechizos[clave][0]}--{clave}")
    if busqueda:
        busqueda.sort()
        print(*busqueda, sep="\n")
def pergaminos_escuela(escuela,hechizos,reservas):
    acumulado=0
    for clave, valor in hechizos.items():
        if valor[1]== escuela:
            acumulado+= reservas[clave][1]
    print(f"Para la escuela {escuela} la cantidad de pergaminos es {acumulado}.")
def leer_opcion():
    try:
        opcion=int(input("OP= "))
        if 0 < opcion < 7:
            return opcion
        else:
            print("Debe seleccionar una opción válida")
    except ValueError:
        print("Debe seleccionar una opción válida")
def menu():
    print('''
   ========= GRIMORIO ASTRALIS =========
1. Pergaminos por escuela de magia
2. Búsqueda de hechizos por rango de precio
3. Actualizar precio de hechizo
4. Agregar hechizo
5. Eliminar hechizo
6. Salir
===========================================''')
def main():
    hechizos = {
    'H001': ['Llamarada Solar', 'elemental', 5, 'C', False, 'Ignus el Ardiente'],
    'H002': ['Escudo de Escarcha', 'elemental', 3, 'C', False, 'Dama Fenwick'],
    'H003': ['Rayo Astral', 'arcana', 7, 'R', False, 'Magíster Orin'],
    'H004': ['Cadena de Almas', 'oscura', 9, 'L', True, 'El Innombrable'],
    'H005': ['Portal Menor', 'arcana', 4, 'R', False, 'Selene Valdour'],
    'H006': ['Toque Vampírico', 'oscura', 6, 'R', True, 'Mordath']
    }
    reservas = {
    'H001': [120, 8],
    'H002': [90, 0],
    'H003': [340, 3],
    'H004': [999, 2],
    'H005': [210, 5],
    'H006': [450, 4]
    }
    while True:
        menu()
        opcion=leer_opcion()
        if opcion ==1:
            escuela=input("Indique el nombre de la escuela que desea consultar: ").lower()
            pergaminos_escuela(escuela,hechizos,reservas)
        elif opcion ==2:
            print("Busqueda por rango de precios(El valor minimo no debe ser mayor al maximo)")
            while True:
                try:
                    minimo=int(input("Ingrese un valor minimo para la busqueda: "))
                    maximo=int(input("Ingrese un valor maximo para la busqueda: "))
                    busqueda_precio(minimo, maximo, hechizos, reservas)
                    break
                except ValueError:
                    print("Debe ingresar valores enteros")
        elif opcion ==3:
            while True:
                codigo=input("Ingrese el codigo del hechizo al que desea actualizar su precio: ").upper()
                try:
                    nuevo_precio=input("Ingrese el nuevo precio para el hechizo: ")
                    if actualizar_precio(codigo, nuevo_precio, reservas):
                        print("Precio actualizado")
                    else:
                        print("El código no existe")
                    actualizar_otro=input("Desea actualizar otro precio (s/n)?: ").lower()
                except ValueError:
                    print("Ingrese solo numeros.")
                if actualizar_otro=="n":
                    break
        elif opcion ==4:
            nuevo_codigo=input("Ingrese el codigo para el nuevo hechizo: ").upper()
            codigo_b=valida_codigo(nuevo_codigo,reservas)
            nuevo_nombre=input("Ingrese el nombre del nuevo hechizo: ")
            nombre_b=valida_nombre(nuevo_nombre)
            escuela=input("Indique a cual de las 3 escuelas pertenece el hechizo (arcana, oscura o elemental): ").lower()
            escuela_b=valida_escuela(escuela)
            poder=input("Ingrese el nivel de poder del nuevo hechizo(solo numeros): ")
            poder_b=valida_poder(poder)
            rareza=input("Indique la rareza del nuevo hechizo('C','R'o'L'): ").upper()
            rareza_b=valida_rareza(rareza)
            es_prohibido=input("Indique si el nuevo hechizo es o no prohibido(s/n): ").lower()
            prohibido_b=valida_prohibicion(es_prohibido)
            nuevo_creador=input("Indique el nombre del creador del nuevo hechizo: ")
            creador_b=valida_creador(nuevo_creador)
            precio_inicial=input("Ingrese el precio del nuevo hechizo: ")
            precio_b=valida_precio(precio_inicial)
            stock=input("Indique la cantidad de pergaminos del nuevo hechizo: ")
            stock_b=valida_stock(stock)
            if codigo_b and nombre_b and escuela_b and poder_b and rareza_b and prohibido_b and creador_b and precio_b and stock_b:
                if agregar_hechizo(nuevo_codigo, nuevo_nombre, escuela, poder, rareza, es_prohibido, nuevo_creador, precio_inicial, stock, hechizos, reservas):
                    print("Hechizo agregado")
                else:
                    print("El código ya existe")
            if not codigo_b:
                print("No puede estar repetido, estar vacio ni ser solo espacios en blanco.")
            if not nombre_b:
                print("No puede estar vacio ni ser solo espacios en blanco.")
            if not escuela_b:
                print("Solo puede ser una de las 3 escuelas 'Elemental','Oscura'o'Arcana'.")
            if not poder_b:
                print("Solo numeros enteros mayores a cero.")
            if not rareza_b:
                print("Debe ser exactamente 'C', 'R' o 'L'.")
            if prohibido_b== -1:
                print("Debe ingresar solo 'S'o'N'.")
            if not creador_b:
                print("No puede estar vacio ni ser solo espacios en blanco.")
            if not precio_b:
                print("Solo numeros enteros mayores a cero.")
            if not stock_b:
                print("Solo numeros enteros mayores o igual a cero.")
        elif opcion ==5:
            codigo=input("indique el codigo del hechizo que desea eliminar: ").upper()
            if eliminar_hechizo(codigo,hechizos,reservas):
                print("Hechizo eliminado")
            else:
                print("El código no existe")
        elif opcion ==6:
            print(f"El grimorio se cierra. Hasta pronto, aprendiz\n")
            break

main()