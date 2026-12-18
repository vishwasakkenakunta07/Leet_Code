class Solution:
    def rightSideView(self, root):
        if not root:
            return []

        q = [root]
        ans = []

        while q:
            n = len(q)

            for i in range(n):
                node = q.pop(0)

                if node.left:
                    q.append(node.left)

                if node.right:
                    q.append(node.right)

                if i == n - 1:
                    ans.append(node.val)

        return ans