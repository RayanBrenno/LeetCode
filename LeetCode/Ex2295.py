# A implementação utiliza um dicionário para armazenar a posição de cada número no array, permitindo localizar diretamente o elemento que será substituído. Para cada operação, recupera sua posição através de pos, atualiza o valor em nums, remove a referência antiga do dicionário e registra o novo número na mesma posição, mantendo as informações sincronizadas até o final das operações.

def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
    pos = {x: i for i, x in enumerate(nums)}

    for x, y in operations:
        index = pos[x]
        nums[index] = y

        pos.pop(x)
        pos[y] = index

    return nums


nums = [1, 2, 4, 6]
operations = [[1, 3], [4, 7], [6, 1]]
print(arrayChange(None, nums, operations))  # Output: [3, 2, 7, 1]
