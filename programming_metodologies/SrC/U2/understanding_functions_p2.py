"""
realizar una funcion que genere
el nombre completo de una persona,
dados su: primer nombre, segundo nombre 
y apellidos
"""
def create_fullname(firstname: str, lastname: str, middelname: str = "") -> str:
    """
    esta funcion genera el nombre completo de una persona
    dados los parametros
    """
    if middelname == "":
        fullname = f"{firstname} {lastname}".title()
    else:
        fullname = f"{firstname} {middelname} {lastname}".title()
    print(fullname)
    return fullname

# positional arguments - argumentos posicionales
fullname = create_fullname("cArLos", "aNtOnio", "ToVar GaRcia")
print(fullname)
# keyword arguments - argumentos clave
create_fullname(lastname="toVar gArCia", middelname="anToNio", firstname="CaRlos")

# mixing positional & keyword arguments
# create_fullname(lastname="tovar garcia", "antonio", "carlos")

# argumentos opcionales
create_fullname("carlos", "tovar Garcia")