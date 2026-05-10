
import math

def soma(a, b):
    return a + b

def subtracao(a, b):
    return a - b

def multiplicacao(a, b):
    return a * b

def divisao(a, b):
    return a / b

def resto(a, b):
    return a % b

def potencia(a, b):
    return a ** b

def raiz(a):
    return math.sqrt(a)

def fatorial(a):
    return math.factorial(a)

def logaritmo(a):
    return math.log(a)

def cosseno(a):
    return math.cos(a)

def seno(a):
    return math.sin(a)

def tangente(a):
    return math.tan(a)


def aplicar_operacao(num1, operacao, num2=None):

    if num2 == None:
        return operacao(num1)

    return operacao(num1, num2)


print(aplicar_operacao(10, soma, 5))
print(aplicar_operacao(10, subtracao, 5))
print(aplicar_operacao(10, multiplicacao, 5))
print(aplicar_operacao(10, divisao, 5))
print(aplicar_operacao(10, resto, 3))
print(aplicar_operacao(2, potencia, 3))

print(aplicar_operacao(9, raiz))
print(aplicar_operacao(5, fatorial))
print(aplicar_operacao(10, logaritmo))
print(aplicar_operacao(0, cosseno))
print(aplicar_operacao(0, seno))
print(aplicar_operacao(0, tangente))