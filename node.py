
class Solution:
    def countNodes(self, root):

        if root is None:
            return 0

        # Calculate leftmost height
        left_height = 0
        node = root

        while node:
            left_height += 1
            node = node.left

        # Calculate rightmost height
        right_height = 0
        node = root

        while node:
            right_height += 1
            node = node.right

        # If both heights are equal, tree is perfect
        if left_height == right_height:
            return (1 << left_height) - 1

        # Otherwise, recursively count both subtrees
        return (
            1
            + self.countNodes(root.left)
            + self.countNodes(root.right)
        )
