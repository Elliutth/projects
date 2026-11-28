
def calcular_promedio(a, b, c):
    suma = a + b + c
    promedio = suma / 3
    return promedio

print(calcular_promedio(7, 9, 0))

def numero_mayor(a, b, c):
    if a > b and a > c:
        return a
    elif a < b and b > c:
        return b
    else:
        return c
    return numero_mayor
print(numero_mayor(7,6,9))

def calculadora(a, b, c):
    
    if c == "+":
        return a + b
    elif c == "-":
        return a - b
    elif c == "*":
        return a * b
    elif c == "**":
        return a ** b
    elif c == "/":
        if b == 0:
            return "No se puede dividir entre cero"
        return a / b
    else:
        return "operacion no valida"
print(calculadora(3, 2, "**"))

estudiante ={"nombre":"raul", "edad":"18", "carrera":"mecatronica", "promedio":9.8 }
print(estudiante["nombre"])
estudiante["promedio"] = 9.9
estudiante["aprovado"] = "verdadero"
print(estudiante["nombre"])
print(estudiante["edad"])
print(estudiante["carrera"])
print(estudiante["promedio"])
print(estudiante["aprovado"])

for clave, valor in estudiante.items():
    print(clave, ":", valor)