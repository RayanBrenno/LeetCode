# A implementação separa o sinal de num2 e utiliza seu valor absoluto para percorrer os dígitos individualmente. Em cada iteração, multiplica o último dígito por uma potência de 10 baseada em count, aplica o sinal e adiciona o resultado a num1. Depois, remove o último dígito de num2 e incrementa count até processar todos os dígitos.

def sum(self, num1: int, num2: int) -> int:
    signal = -1 if num2 < 0 else 1
    num2 = abs(num2)
    count = 0

    while num2 > 0:
        num1 += (10 ** count) * (num2 % 10) * signal
        count += 1
        num2 //= 10

    return num1


num1 = 5
num2 = 3
print(sum(None, num1, num2))
