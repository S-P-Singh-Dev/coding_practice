# Binary Tree Level Order Traversal II
# Difficulty: Medium
# Topic: Binary Tree, BFS
# Time: O(n) | Space: O(n)
#
# Approach:
# Use a queue to perform a breadth-first search (BFS) while storing nodes at each level. After visiting all nodes at a level, insert them at the beginning of a result list to achieve reverse order.
#
# Solution:

from collections import deque

def levelOrderBottom(root):
    if not root:
        return []
    result = []
    queue = deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.insert(0, level)
    return result
