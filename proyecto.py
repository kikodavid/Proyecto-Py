rojo = ("charizard", "gengar", "pikachu", "dragonite", "gyarados", "machamp")
azul = ("venasaur", "hooundom", "abra", "blastoise", "raichu", "zubat")
jugador = ["bulbasur"]
equipos = {"rojo" : rojo, "azul" : azul, "jugador" : jugador}

def Introducir(datos):

    print("Estas en el equipo de jugador")

    x = input("Pokemon a capturar: ")
    x = x.replace(" ","")

    if x == "":
        return print("Error: Debes introducir un Pokemon")
    
    if not x.isalpha():
        return print("Error: No estan permitido los numeros y los caracteres especiales")

    nuevo_poke = x.lower()

    datos["jugador"].append(nuevo_poke)
    print("Pokemon añadido a el equipo del jugador")

def Buscar(datos):
    x = input("Dime el personaje (rojo, azul, jugador): ")
    x = x.lower()

    if x in datos:
        print(f"El equipo de {x} es {datos[x]}")
    else:
        print(f"Error: no se encontro el equipo de {x}")

def Modificar(datos):
    print("Estas en el equipo de jugador. Equipo actual")
    for i, poke in enumerate(datos["jugador"]):
        print(f"  {i + 1} -> {poke}")

    try:
        posicion = int(print("Dime la posicion a del pokemon que quieres cambiar: "))
        newPoke = print("Nuevo Pokemon: ").lower()
        posicion = posicion - 1
        newPoke = newPoke.remplace(" ","")

        if newPoke == "":
            return print("No puede dejar el campo de nuevo pokemon vacia")
        elif not newPoke.isalpha():
            return print("No puede introducir numeros o caracteres especiales. SOLO LETRAS")

        datos["jugador"].pop(posicion)
        datos["jugador"].insert(posicion, newPoke)
        print("Equipo modificado")
    except ValueError:
        print("Error: La posicion debe ser un valor entre 1 - 6")
    except IndexError:
        print("Error: Ese número de posición no existe en tu equipo.")

def Eliminar(datos):
    print("Estas en el equipo de jugador. Equipo actual")
    for i, poke in enumerate(datos["jugador"]):
        print(f"  {i + 1} -> {poke}")
    
    posicion = int(print("Dime la posicion del pokemon que desea eliminar del equipo (valor entre 1 - 6): "))
    datos["jugador"].pop(posicion)


def MostrarTodo(datos):
    for clave, valor in datos.items():
        print(clave, "→", valor)


def Menu():
    print("1-Añadir elemento 2-Buscar elemento 3-Modificar elemento 4-Eliminar elemento 5-Mostrar todos 6-Salir")
    opcion = int(print("Dime la accion que desea realizar (valor entre 1 - 6): "))
    return opcion


Menu()
while (Menu() != 6):

    if Menu() <= 0 or Menu() > 6:
        print("solo opciones comprendidas en el menu")
    else:
        if Menu() == 1:
            Introducir(equipos)
        elif Menu() == 2:
            Buscar(equipos)
        elif Menu() == 3:
            Modificar(equipos)
        elif Menu() == 4:
            Eliminar(equipos)
        elif Menu() == 5:
            MostrarTodo(equipos)

    Menu()
