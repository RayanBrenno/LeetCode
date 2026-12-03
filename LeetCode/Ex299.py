# A implementação primeiro percorre as duas strings para contar os bulls, que são os caracteres iguais nas mesmas posições. Em seguida, utiliza Counter para contar a frequência de cada caractere nas duas strings e calcula a quantidade total de ocorrências em comum usando o menor valor entre as frequências. Por fim, subtrai os bulls dessa quantidade para obter os cows e retorna o resultado no formato "xAyB".


from collections import defaultdict, Counter


def getHint(self, secret: str, guess: str) -> str:
    bulls = 0
    # count1, count2 = defaultdict(int), defaultdict(int)

    for x, y in zip(secret, guess):
        if x == y:
            bulls += 1
        # else:
        #     count1[x] += 1
        #     count2[y] += 1

    count1, count2 = Counter(secret), Counter(guess)
    cows = 0
    for x, y in count2.items():
        cows += min(count1[x], count2[x])

    return f"{bulls}A{cows - bulls}B"


secret = "1807"
guess = "7810"
print(getHint(None, secret, guess))  # Output: "1A3B"
