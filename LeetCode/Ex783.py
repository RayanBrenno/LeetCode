# A implementação utiliza DFS recursivo para percorrer a Binary Search Tree (BST), visitando primeiro os nós à esquerda, depois o nó atual e, por último, os nós à direita (Inorder Traversal). Como uma BST mantém os valores menores à esquerda e os maiores à direita, esse percurso visita todos os nós em ordem crescente. Durante a execução, a variável prev armazena o valor do último nó visitado, permitindo comparar cada nó com seu antecessor e atualizar ans com a menor diferença encontrada. O nonlocal permite modificar essas variáveis dentro da função recursiva, mantendo seus valores entre as chamadas. Ao final, retornamos ans com a menor diferença entre dois nós da árvore.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def minDiffInBST(self, root: TreeNode | None) -> int:
        ans = float("inf")
        prev = None

        def dfs(node):
            nonlocal ans, prev

            if not node:
                return

            dfs(node.left)

            if prev is not None:
                ans = min(ans, node.val - prev)

            prev = node.val

            dfs(node.right)

        dfs(root)
        return ans


root = TreeNode(10)
root.left = TreeNode(5)
root.right = TreeNode(15)
root.left.left = TreeNode(2)
root.left.right = TreeNode(7)
root.right.right = TreeNode(20)

solution = Solution()
print(solution.minDiffInBST(root))  # Output: 1
