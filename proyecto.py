# Tuplas para los equipos rivales (no se van a modificar) y lista para el jugador
rojo = ("charizard", "gengar", "pikachu", "dragonite", "gyarados", "machamp")
azul = ("venasaur", "hooundom", "abra", "blastoise", "raichu", "zubat")
jugador = ["bulbasur"]

# Estructura principal del programa: diccionario con los 3 equipos
equipos = {"rojo" : rojo, "azul" : azul, "jugador" : jugador}


def Introducir(datos):
    """Pide el nombre de un Pokémon, valida que sea texto y lo añade al equipo del jugador."""
    print("CAPTURAR POKÉMON")

    # Comprobamos que no tenga ya los 6 Pokémon máximos
    if len(datos["jugador"]) >= 6:
        print("Error: Tu equipo ya está lleno (máximo 6 Pokémon) primero libera uno.")
        return

    # Quitamos espacios por si nos cuelan un espacio en el nombre
    x = input("Pokémon a capturar: ").replace(" ", "")

    # Validamos que no lo deje vacío ni meta números o símbolos raros
    if x == "":
        print("Error: Debes introducir un Pokémon.")
        return
    if not x.isalpha():
        print("Error: No están permitidos los números ni caracteres especiales.")
        return

    # Lo pasamos a minúsculas para mantener el formato de las tuplas y lo añadimos
    nuevo_poke = x.lower()
    datos["jugador"].append(nuevo_poke)
    print(f"¡{nuevo_poke.capitalize()} añadido al equipo del jugador!")


def Buscar(datos):
    """Busca un entrenador en el diccionario por su clave y muestra su equipo."""

    x = input("Dime el personaje (rojo, azul, jugador): ").strip()
    x = x.lower()

    # Comprobamos si la clave existe en el diccionario antes de acceder
    if x in datos:
        print(f"El equipo de {x} es {datos[x]}")
        return datos[x]
    else:
        print(f"Error: no se encontró el equipo de {x}")
        return None


def Modificar(datos):
    """Muestra el equipo del jugador y sustituye el Pokémon de la posición elegida."""

    print("Estas en el equipo de jugador. Equipo actual")

    # Recorremos la lista con enumerate para mostrar posiciones del 1 al 6 al usuario
    for i, poke in enumerate(datos["jugador"]):
        print(f"  {i + 1} -> {poke}")

    try:
        posicion = int(input("Dime la posicion a del pokemon que quieres cambiar: "))
        # Restamos 1 porque el usuario ve del 1 al 6 pero las listas empiezan en 0
        posicion = posicion - 1
       
        newPoke = input("Nuevo Pokemon: ").lower()
        newPoke = newPoke.replace(" ","")

        # Validaciones igual que al añadir
        if newPoke == "":
            return print("No puede dejar el campo de nuevo pokemon vacia")
        elif not newPoke.isalpha():
            return print("No puede introducir numeros o caracteres especiales. SOLO LETRAS")

        # Sacamos el antiguo y metemos el nuevo en la misma posición
        datos["jugador"].pop(posicion)
        datos["jugador"].insert(posicion, newPoke)
        print("Equipo modificado")
    except ValueError:
        # Salta si mete letras en vez de un número en la posición
        print("Error: La posicion debe ser un valor entre 1 - 6")
    except IndexError:
        # Salta si mete un número que se sale del tamaño de la lista
        print("Error: Ese número de posición no existe en tu equipo.")

def Eliminar(datos):
    """Borra un Pokémon del equipo del jugador según la posición elegida."""
    print("Estas en el equipo de jugador. Equipo actual:")

    # Si la lista está vacía salimos directamente para no liar al usuario
    if not datos["jugador"]:
        print("Tu equipo está vacío, no puedes eliminar ningún Pokémon.")
        return

    for i, poke in enumerate(datos["jugador"]):
        print(f"  {i + 1} -> {poke}")

    try:
        posicion = int(input("Dime la posición del Pokémon que desea eliminar del equipo (valor entre 1 - 6): ")) - 1
        if posicion < 0:
            raise IndexError

        # El pop borra por índice y nos devuelve el nombre para mostrarlo por pantalla
        eliminado = datos["jugador"].pop(posicion)
        print(f"Has eliminado a {eliminado} de tu equipo.")

    except ValueError:
        print("Error: Debes introducir un número entero válido.")
    except IndexError:
        print("Error: Esa posición no existe en tu equipo.")


def MostrarTodo(datos):
    """Recorre todo el diccionario e imprime cada entrenador con su equipo."""
    for clave, valor in datos.items():
        print(clave, "→", valor)


def Menu():
    """Muestra el menú por consola y devuelve la opción numérica elegida."""
    print("1-Añadir_Pokemon 2-Buscar 3-Modificar_Equipo 4-Liverar_Pokemon 5-Mostrar_todos 6-Salir")
    try:
        opcion = int(input("Dime la accion que desea realizar (valor entre 1 - 6): "))
        return opcion
    except ValueError:
        # Si mete algo que no sea un numero devolvemos -1 para que el while muestre el mensaje de error
        return -1

# Inicializamos la variable a 0 para entrar en el bucle y repetir hasta que se pulse 6
opcion = 0
while opcion != 6:
    opcion = Menu()

    if opcion == 1:
        Introducir(equipos)
    elif opcion == 2:
        Buscar(equipos)
    elif opcion == 3:
        Modificar(equipos)
    elif opcion == 4:
        Eliminar(equipos)
    elif opcion == 5:
        MostrarTodo(equipos)
    elif opcion == 6:
        print("Adios Entrenador")
    else:
        print("Error: Solo se permiten opciones comprendidas entre 1 y 6.")
