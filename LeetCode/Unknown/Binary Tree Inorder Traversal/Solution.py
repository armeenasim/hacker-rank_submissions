class Solution:
    def inorderTraversal(self, root):
        result = []

        def inorder(node):
            if node is None:
                return
