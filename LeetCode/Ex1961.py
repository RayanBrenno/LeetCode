# A implementação percorre as palavras de words, concatenando cada uma em ans e verificando se o resultado corresponde a s. Caso ans fique igual a s, retorna True; se ultrapassar o tamanho de s, retorna False, pois não será mais possível encontrar uma correspondência. Se terminar o loop sem encontrar uma igualdade, retorna False.

def isPrefixString(self, s: str, words: list[str]) -> bool:
    ans = ""

    for word in words:
        ans += word

        if ans == s:
            return True

        if len(ans) > len(s):
            return False

    return False


s = "iloveleetcode"
words = ["i", "love", "leetcode", "apples"]
print(isPrefixString(None, s, words))  # Output: True
