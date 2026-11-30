# Utilizo uma lista para armazenar os scores válidos e percorro as operações aplicando cada regra: adiciono números diretamente, somo os dois últimos valores quando encontro +, dobro o último valor com D e removo o último score com C usando pop(). Ao final, retorno a soma de todos os valores restantes na lista.


def calPoints(self, operations: list[str]) -> int:
    ans = []

    for x in operations:
        if x == "+":
            ans.append(ans[-1] + ans[-2])
        elif x == "D":
            ans.append(ans[-1] * 2)
        elif x == "C":
            ans.pop()
        else:
            ans.append(int(x))

    return sum(ans)


operations = ["5", "2", "C", "D", "+"]
print(calPoints(None, operations))
