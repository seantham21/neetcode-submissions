# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        que = deque([root])
        lca = root.val

        while que:
            curr = que.popleft()
            if ((curr.val < p.val and curr.val > q.val)
                or (curr.val < q.val and curr.val > p.val)
                or (curr.val == p.val or curr.val == q.val)):
                    return curr
            
            if p.val < curr.val:
                que.append(curr.left)
                lca = curr.left
            else:
                que.append(curr.right)
                lca = curr.right
        
        return lca
