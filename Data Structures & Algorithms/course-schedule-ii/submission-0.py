class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        neighbours: Dict[int, Set[int]] = {}
        order = []
        order_set = set()

        visited_in_exp = set()
        time = 0
        
        for c in range(numCourses):
            neighbours[c] = set()

        for c, p in prerequisites:
            neighbours[c].add(p)
        
        def explore(c):
            if c in visited_in_exp:
                return False
            
            visited_in_exp.add(c)
            for n in neighbours[c]:
                if not explore(n):
                    return False
            visited_in_exp.remove(c)
            neighbours[c] = set()
            
            if c not in order_set:
                order_set.add(c)
                order.append(c)

            return True
            
        for c in range(numCourses):
            if not explore(c):
                return []
        
        return order
                
        
            
                
        
