# A solução percorre o array mantendo em aux o maior peso do shipment atual. Quando encontra um peso menor que esse máximo, identifica um shipment balanceado, incrementa ans e reinicia aux para começar um novo shipment. Caso contrário, atualiza o máximo com o peso atual. Ao final, retorna a quantidade máxima de shipments balanceados encontrados.

from typing import List


def maxBalancedShipments(self, weight: List[int]) -> int:
    ans = 0
    aux = float("-inf")

    for x in weight:
        if x < aux:
            ans += 1
            aux = float("-inf")
        else:
            aux = max(aux, x)

    return ans


weight = [3, 2, 5, 4, 1]
print(maxBalancedShipments(None, weight))  # Output: 2
