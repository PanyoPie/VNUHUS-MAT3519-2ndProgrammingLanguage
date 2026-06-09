# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> List[List[int]]:
      r = []

      def dfs(node, s, l):
        if not node:
          return
        
        l.append(node.val)
        s -= node.val

        if not node.left and not node.right and s == 0:
          r.append(l.copy())
        else:
          dfs(node.left, s, l)
          dfs(node.right, s, l)
        
        l.pop()
      
      dfs(root, targetSum, [])
      return r