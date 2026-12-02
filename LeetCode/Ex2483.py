# A solução percorre a string contando a diferença entre as penalidades, diminuindo o contador quando encontra Y e aumentando quando encontra N. Sempre que o contador atinge um valor menor que o melhor encontrado anteriormente, atualiza a resposta com a posição atual (x + 1), garantindo o horário de fechamento com a menor penalidade.


def bestClosingTime(self, customers: str) -> int:
    ans = 0
    aux = 0
    count = 0

    for x in range(len(customers)):
        count += -1 if customers[x] == "Y" else 1

        if count < aux:
            ans = x + 1
            aux = count

    return ans


customers = "YYNY"
print(bestClosingTime(None, customers))
