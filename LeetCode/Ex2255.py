# A implementação utiliza Counter para contar a frequência de cada palavra em words e percorre os caracteres de s, construindo gradualmente cada prefixo em aux. A cada iteração, consulta quantas vezes esse prefixo aparece em words e adiciona essa quantidade em ans. Ao final, retorna o total de palavras que são prefixos de s.

from collections import Counter


def countPrefixes(self, words: list[str], s: str) -> int:
    words = Counter(words)
    ans = 0
    aux = ""
    for x in s:
        aux += x
        ans += words[aux]
    return ans


words = ["a", "b", "c", "ab", "bc", "abc"]
s = "abc"
print(countPrefixes(None, words, s))  # Output: 3
