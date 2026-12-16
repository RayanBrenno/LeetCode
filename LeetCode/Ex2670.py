# A implementação utiliza um set para acompanhar os elementos distintos do prefixo e um Counter para controlar as frequências dos elementos do sufixo. A cada iteração, decrementa a frequência do elemento atual em right, removendo-o do contador quando sua frequência chega a zero, adiciona-o ao conjunto left e calcula a diferença entre as quantidades de elementos distintos dos dois lados, armazenando o resultado em ans.

from typing import List
from collections import Counter


def distinctDifferenceArray(self, nums: List[int]) -> List[int]:
    n = len(nums)
    ans = [0] * n
    left = set()
    right = Counter(nums)

    for x in range(n):
        right[nums[x]] -= 1

        if right[nums[x]] == 0:
            del right[nums[x]]

        left.add(nums[x])
        ans[x] = len(left) - len(right)

    return ans


nums = [1, 2, 3, 4, 5]
print(distinctDifferenceArray(None, nums))
