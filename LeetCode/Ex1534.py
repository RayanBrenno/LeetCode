# A implementação percorre todas as combinações possíveis de três elementos do array, garantindo que os índices estejam na ordem i < j < k. Para cada combinação, verifica se as diferenças absolutas entre os valores atendem aos limites a, b e c. Quando todas as condições são satisfeitas, incrementa ans, que é retornado ao final com a quantidade total de triplets válidos.

from typing import List


def countGoodTriplets(self, arr: List[int], a: int, b: int, c: int) -> int:
    n = len(arr)
    ans = 0
    for i in range(n - 2):
        for j in range(i + 1, n - 1):
            for k in range(j + 1, n):
                if (
                    abs(arr[i] - arr[j]) <= a
                    and abs(arr[j] - arr[k]) <= b
                    and abs(arr[i] - arr[k]) <= c
                ):
                    ans += 1
    return ans


arr = [3, 0, 1, 1, 9, 7]
a = 7
b = 2
c = 3
print(countGoodTriplets(None, arr, a, b, c))  # Output: 4
