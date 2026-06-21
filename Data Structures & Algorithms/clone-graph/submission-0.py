"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

"""
Approach:
Start at the given start node. 
Initialize a new node that copy start node's value.
Perform DFS: go through the start node's neighbors, copying each of them into new node's neighbors.

Time: O(V + E) where V is the number of nodes and E is the number of edges in the graph
Space: O(V) where V is the number of nodes in the graph
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        visited = {}
        node_copy = self.cloneGraphDFS(node, visited)
        return node_copy
        
    def cloneGraphDFS(self, node: Optional['Node'], visited: Set[Optional['Node']]) -> Optional['Node']:
        if not node:
            return None
            
        visited[node.val] = Node(val=node.val)
        neighbors = []
        for neighbor in node.neighbors:
            if neighbor.val not in visited:
                neighbor_copy = self.cloneGraphDFS(neighbor, visited)
            else:
                neighbor_copy = visited[neighbor.val]
            neighbors.append(neighbor_copy)

        visited[node.val].neighbors = neighbors

        return visited[node.val]        
        
