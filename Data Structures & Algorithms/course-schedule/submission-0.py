class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        neighbours: Dict[int, Set[int]] = {}
        visited_in_exp = set()
        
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
            
            return True
            
            

        for c in range(numCourses):
            if not explore(c):
                return False
        
        return True
                
        
            
                
        
