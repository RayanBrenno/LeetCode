# A implementação percorre a string a partir das extremidades, comparando os caracteres das posições simétricas. Ao encontrar o primeiro par de caracteres iguais, retorna seu índice inicial. Caso nenhum par corresponda, retorna -1.


def firstMatchingIndex(self, s: str) -> int:
    n = len(s)
    for x in range(n // 2 + 1):
        if s[x] == s[n - 1 - x]:
            return x
    return -1


s = "abccba"
print(firstMatchingIndex(None, s))
