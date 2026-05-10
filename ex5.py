
memo = {}

def T(n):

    if n in memo:
        return memo[n]

    if n == 0:
        return 0

    if n == 1:
        return 1

    resultado = T(n - 1) + 2 * T(n - 2)

    memo[n] = resultado

    return resultado


print(T(0))
print(T(1))
print(T(2))
print(T(3))
print(T(4))
print(T(5))


# lambda

sequencia = lambda n: T(n)

print(sequencia(6))