# A implementação converte a string em uma lista para permitir alterações nos caracteres e percorre os índices ímpares, utilizando o dígito de cada posição para deslocar a letra anterior. Para isso, converte a letra em seu valor ASCII com ord(), soma o valor do dígito convertido com int() e utiliza chr() para obter a nova letra. Por fim, junta os caracteres da lista com "".join(ans) e retorna a string modificada.

def replaceDigits(self, s: str) -> str:
    ans = list(s)

    for x in range(1, len(ans), 2):
        ans[x] = chr(ord(ans[x - 1]) + int(ans[x]))

    return "".join(ans)


s = "a1c1e1"
print(replaceDigits(None, s))  # Output: "abcdef"
