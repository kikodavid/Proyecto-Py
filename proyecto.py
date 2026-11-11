rojo = ("charizard", "gengar", "pikachu", "dragonite", "gyarados", "machamp")
azul = ("benasour", "hooundom", "abra", "blastoise", "raichu", "zubat")
jugador = ["bulbasur"]
equipos = {"rojo" : rojo, "azul" : azul, "jugador" : jugador}

def Introducir(equipos):
    x = input("Introduce un pokemon: ")
    x = x.replace(" ","")

    if x == "":
        return print("Error: Debes introducir un Pokemon")
    
    if not x.isalpha():
        return print("Error: No estan permitido los numeros y los caracteres especiales")

    nuevo_poke = x.lower()

    equipos["jugador"].append(nuevo_poke)
    print("Pokemon añadido a el equipo del jugador")

def buscar(equipos):
    x = input("Dime el personaje (rojo, azul, jugador): ")
    x = x.lower()


# Introducir(equipos)

for clave, valor in equipos.items():
    print(clave, "→", valor)