# A implementação percorre a string procurando hamsters e prioriza colocar um balde à direita deles quando há espaço disponível, contando o balde e pulando as duas posições seguintes, já que o próximo hamster também pode ser atendido por ele. Caso não seja possível colocar à direita, verifica se existe espaço à esquerda; se nenhuma das opções for possível, retorna -1.

def minimumBuckets(self, hamsters: str) -> int:
    # n = len(hamsters)
    # x = ans = 0

    # while x < n:
    #     if hamsters[x] == "H":
    #         if x + 1 < n and hamsters[x+1] == ".":
    #             ans += 1
    #             x += 2

    #         elif x - 1 >= 0 and hamsters[x-1] == ".":
    #             ans += 1

    #         else:
    #             return -1
    #     x += 1

    # return ans

    if 'HHH' in f'H{hamsters}H':
        return -1
    return hamsters.count('H') - hamsters.count('H.H')


hamsters = "H..H"
print(minimumBuckets(None, hamsters))  # Output: 2
