class Solution(object):
    def dfs(self, node, level, result):
        if node is None:
            return

        if len(result) == level:
            result.append([])

        result[level].append(node.val)

        self.dfs(node.left, level + 1, result)
        self.dfs(node.right, level + 1, result)

    def levelOrder(self, root):
        if root is None:
            return []

        result = []
        self.dfs(root, 0, result)

        return result