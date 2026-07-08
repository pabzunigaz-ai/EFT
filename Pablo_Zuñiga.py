opcion = 0
planes = {}
inscripciones = {}
def leer_opcion():
    while True:   
        print("========== MENÚ PRINCIPAL ==========")
        print("1. Cupos por tipo de plan")
        print("2. Búsqueda de planes por rango de precio")
        print("3. Actualizar precio de plan")
        print("4. Agregar plan")
        print("5. Eliminar plan")
        print("6. Salir")
        print("=====================================")
        try:
            opcion = int(input("Ingrese una opcion 1-6: "))
            if opcion > 0:
                return opcion
        except ValueError:
            print("Ingrese una opción entre 1-6.")

def cupos_tipos(plan):
            cupos = 0
            plan_strip = plan.strip().lower()
            if plan_strip == "mensual" or plan_strip == "trimestral" or plan_strip == "anual":
                for i, dato in planes.items():
                    if planes[dato][1].lower().strip() == plan_strip:
                        codigo = i
                
                for codigo_2, dato in inscripciones.items():
                            if codigo == codigo_2:
                                cupos += inscripciones[codigo_2][1]

                if cupos == 0:
                        print("No se encuentra registrado ningun plan.")
    
                else:
                    print(f"Cupos disponibles: {cupos}")
    
            else:
                 print("El tipo de plan dee ser mensual, trimestral o anual. ")

            
                

def busqueda_precio(p_min, p_max):
            lista_planes = []
            num = -1
    
            for clave, dato in inscripciones.items():
                if p_min <= inscripciones[dato][0] <= p_max:
                    nombre_clave = clave

            for clave, dato in planes.items():
                if nombre_clave == clave:
                    nombre = planes[clave][0]
                    lista_planes.append(f"{nombre}--{nombre_clave}")
                    
            if num >= 0:        
                for i in (lista_planes):
                    num += 1
                    print(lista_planes[num])
            else:
                print("No existen planes por el momento")
        
def buscar_codigo(codigo)                     :
            for clave in inscripciones.keys():
                if clave == codigo.lower().strip():
                    return True
            return False
                    
def actualizar_precio(codigo, precio):
            if buscar_codigo(codigo):
                inscripciones[codigo][0] = precio
                return True
            else:
                return False
            
def codigo_validar(codigo):
            if codigo != "":
                buscar_codigo(codigo)
                return True
            else:
                return False

def nombre_validar(nombre):
    return nombre > ""

def tipo_validar(tipo):
    tipo_clean = tipo.lower().strip()
    if tipo_clean != "mensual" and tipo_clean != "trimestral" and tipo_clean != "anual":
         return False
    else:
         return True

def duracion_validacion(duracion):
    try:        
        duracion_int = int(duracion)
        return duracion_int > 0
    except ValueError:
         return False

def piscina_validacion(piscina):
     if piscina == 's':
         return True
     elif piscina == 'n':
          return True
     else:
          return False

def clases_validaciones(clases):
     return clases != ""

def horario_val(hor):
     return hor != ""

def precio_val(precio):
    try:
        precio_int  = int(precio)
        return precio_int > 0
    except ValueError:
         return False

def cupos_val(cupos):
    try:
        cupos_int = int(cupos)
        return cupos_int >= 0
    except ValueError:
         return False

def agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina, incluye_clases, horario, precio, cupos):
            if buscar_codigo(codigo):
                planes = {
                    codigo: [nombre, tipo, duracion, acceso_piscina, incluye_clases, horario]
                }
                inscripciones = {
                    codigo : [precio, cupos]
                }
                return True
            else:
                return False


def eliminar_plan(codigo_bare):
            codigo = codigo_bare
            if buscar_codigo(codigo):
                for i in inscripciones.keys():
                    if codigo == inscripciones[i]:
                        del inscripciones[codigo]
                        break
                for i in planes.keys():
                    if codigo == planes[i]:
                        del inscripciones[codigo]
                        return True
            else:
                return False

while opcion != 6:
    opcion = leer_opcion()


    if opcion == 1:
        tipo_plan = input("Ingrese un plan mensual, trimestral o anual: ")
        cupos_tipos(tipo_plan)
    elif opcion == 2:
        try:
            precio_min = int(input("Ingrese el precio minimo: "))
            precio_max = int(input("Ingrese el precio maximo: "))
            if 0 <= precio_min <= precio_max >= 0:
                busqueda_precio(precio_min, precio_max)
        except ValueError:
             print("Ingrese un número.")

    elif opcion == 3:
        while True:
            codigo_buscar = input("Ingrese un codigo: ")
            nuevo_precio = int(input("Nuevo precio: "))
            actualizar_precio(codigo_buscar, nuevo_precio)
            if actualizar_precio(codigo_buscar, nuevo_precio):
                 print("Precio actualizado")
            else:
                print("El código no existe")
            res = input("¿Desea actualizar otro precio (s/n)?")
            if res == "s":
                print()
            elif res == "n":
                break
    elif opcion == 4:
        codigo_new = input("Ingrese un codigo: ")
        nombre_new = input("Ingrese un nombre: ")
        tipo_new = input("Ingrese un tipo (mensual/trimestral/anual): ")
        duracion_new = input("Ingrese una duración: ")
        piscina_new = input("Tendra acceso a la piscina (s/n)? ")
        clases_new = input("Incluira clases (s/n)? ")
        horario_new = input("Ingrese una hora de ingreso: ")
        precio_new = input("Ingrese el  precio: ")
        cupos_new = input("Ingrese la cantidad de cupos: ")
        if not codigo_validar(codigo_new):
            print("El codigo no puede ir vacio y no puede existir ya")
        elif not nombre_validar(nombre_new):
            print("El nombre no puede ir vacio")
        elif not tipo_validar(tipo_new):
            print("El tipo tiene que ser mensual, trimestral o anual.")
        elif not duracion_validacion(duracion_new):
            print("La duracion tiene que ser un numero entero mayor a 0")
        elif not piscina_validacion(piscina_new):
            print("Debe escribir s o n")
        elif not clases_validaciones(clases_new):
            print("Deve escribir s o n")
        elif not horario_val(horario_new):
            print("Este campo no puede estar vacio")
        elif not precio_val(precio_new):
            print("Debe escribir un numero entero mayor a 0")
        elif not cupos_val(cupos_new):
            print("Error, ingrese un numero entero mayor o igual que 0")
        else:
            agregar_plan(codigo_new, nombre_new, tipo_new, duracion_new, piscina_new, clases_new, horario_new, precio_new, cupos_new)
            print("El plan fue agregado")
    elif opcion == 5:
        codigo_del = input("Codigo a eliminar: ")
        eliminar_plan(codigo_del)
        if eliminar_plan(codigo_del):
            print("El plan a sido eliminado")
        else:
            print("El plan no se encuentra en el sistema")
    elif opcion == 6:
        print("Progrma finalizado.")
        break
    else:
        print("Debe seleccionar una opción válida")
