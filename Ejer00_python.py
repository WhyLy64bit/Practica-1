"""Introducción a Python 3: tipos de datos y operadores.
   Version python del codigo de C++
"""
import math  # Funciones matemáticas, como fmod.


def main():
    print("\nHola Mundo...")

    # 1. TIPOS DE DATOS Y SALIDA CON FORMATO
    # Python tiene tipado dinámico: el tipo pertenece al objeto referenciado.
    i = 2
    a = 2.12       # float, habitualmente de precisión doble.
    b = 'm'        # str de longitud 1; no hay un tipo char independiente.
    palabra = "Hola"
    palabra2 = "Mundo"
    estado = True

    print("\n1. TIPOS DE DATOS Y SALIDA")
    # El formato % usa especificadores similares a los de C.
    # %d (entero), %f (flotante), %c (carácter), %s (cadena).
    print("i = %d" % i)
    print("a (1 decimal) = %.1f" % a)
    print("a (2 decimales) = %.2f" % a)
    print("b = %c" % b)
    print("palabra = %s" % palabra)
    # Las f-strings permiten evaluar expresiones dentro de llaves.
    print(f"palabra2 = {palabra2}")
    print(f"bool (formato numerico): {int(estado)}")
    print(f"bool (formato textual): {estado}")
    # print agrega un salto de línea por defecto; end cambia el terminador.
    # flush=True vacía el búfer. No existe endl en Python.
    print("Ejemplo de salto de linea", end="\n")
    print("Ejemplo de flush", end="", flush=True)
    print(" (misma linea)")

    # 2. OPERADORES ARITMÉTICOS
    x, y = 10, 4
    c, d = 3.0, 5.0
    print("\n2. OPERADORES ARITMETICOS (x=10, y=4)")
    print(f"x + y = {x + y}")
    print(f"x - y = {x - y}")
    print(f"x * y = {x * y}")
    print(f"x / y = {x / y}")
    print(f"x // y = {x // y}")
    print(f"x % y = {x % y}")
    print(f"+x = {+x}")
    print(f"-x = {-x}")
    print(f"x ** y = {x ** y}")  # Potencia; ^ es XOR, no potencia.
    print(f"pow(x, y) = {pow(x, y)}")

    # 3. DIVISIÓN Y CONVERSIONES
    print("\n3. DIVISION Y CONVERSIONES (c=3.0, d=5.0)")
    # // calcula el cociente redondeado hacia menos infinito.
    resultado2 = float(x // y)
    print(f"float(x // y) = {resultado2}")
    # / produce un float con los operandos int de este ejemplo.
    resultado2 = x / y
    print(f"x / y = {resultado2}")
    resultado2 = float(x) / y  # Conversión explícita, innecesaria para /.
    print(f"float(x) / y = {resultado2}")
    print(f"x / c = {x / c:.6g}")
    resultado1 = int(x / c)  # int() trunca hacia cero, no redondea.
    print(f"int(x / c) = {resultado1}")
    print(f"d / c = {d / c:.6g}")
    resultado1 = int(d / c)
    print(f"int(d / c) = {resultado1}")
    # % admite enteros y flotantes. Para un resultado no nulo,
    # % sigue el signo del divisor y fmod el signo del dividendo.
    print(f"d % c = {d % c}")
    print(f"math.fmod(d, c) = {math.fmod(d, c)}")
    print(f"-10 / 4 = {-10 / 4}")
    print(f"-10 // 4 = {-10 // 4}")
    print(f"-10 % 4 = {-10 % 4}")
    print(f"10 / -4 = {10 / -4}")
    print(f"10 // -4 = {10 // -4}")
    print(f"10 % -4 = {10 % -4}")
    print(f"-5.0 % 3.0 = {-5.0 % 3.0}")
    print(f"math.fmod(-5.0, 3.0) = {math.fmod(-5.0, 3.0)}")

    # 4. INCREMENTO Y DECREMENTO
    # Python no tiene operadores ++ ni -- de incremento/decremento.
    # ++t y --t son aplicaciones repetidas de signos unarios; no modifican t.
    # Se simulan los cuatro casos con instrucciones independientes.
    print("\n4. INCREMENTO Y DECREMENTO (t inicial=10)")
    t = x
    anterior = t
    t += 1
    print(f"Equivalente a t++: {anterior}; t final: {t}")
    t = x
    t += 1
    print(f"Equivalente a ++t: {t}; t final: {t}")
    t = x
    anterior = t
    t -= 1
    print(f"Equivalente a t--: {anterior}; t final: {t}")

main()