def suma(a, b):
    return a + b

def resta(a, b):
    return a - b

if __name__ == "__main__":
    print("Calculadora básica")
    print("Suma 2 + 2 =", suma(2, 2))
    print("Resta 5 - 3 =", resta(5, 3))

#multiplicacion

def multiplicacion(a, b):
    return a * b

if __name__ == "__main__":
    print("Multiplicación 3 x 4 =", multiplicacion(3, 4))


    # division

def division(a, b):
    if b == 0:
        return "Error: no se puede dividir por cero"
    return a / b

if __name__ == "__main__":
    print("División 10 / 2 =", division(10, 2))