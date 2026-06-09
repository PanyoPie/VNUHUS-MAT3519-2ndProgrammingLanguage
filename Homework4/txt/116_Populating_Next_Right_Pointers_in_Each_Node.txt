"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next
"""

class Solution:
    def connect(self, root):
      if not root:
        return None
      
      q = deque([root])
      while q:
        right = None

        for _ in range(len(q)):
          current = q.popleft()
          current.next, right = right, current

          if current.right:
            q.extend([current.right, current.left])

      return root