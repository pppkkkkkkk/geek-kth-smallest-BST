'''
class Node:
    def __init__(self, val):
        self.right = None
        self.data = val
        self.left = None
'''
import heapq

class Solution:
    # Return the kth smallest element in the given BST 
    def kthSmallest(self, root, k): 
        #code here.

        
        # rank = 0
        # stack = []
        # curr = root
        
        # while curr or stack:
        #     while curr:
        #         stack.append(curr) 
        #         curr = curr.left
            
        #     curr = stack.pop()
        #     rank += 1
        #     if rank == k:
        #         return curr.data
            
        #     curr = curr.right
            
        # return -1
                
            
            
            
            
    
        heap = []
        def dfs(node):
            if not node:
                return 
            heapq.heappush(heap, node.data)
            dfs(node.left)
            dfs(node.right)
            
        dfs(root)
        while k > 0 and heap:
            val = heapq.heappop(heap)
            k -= 1
            
        if k > 0:
            return -1
        return val 