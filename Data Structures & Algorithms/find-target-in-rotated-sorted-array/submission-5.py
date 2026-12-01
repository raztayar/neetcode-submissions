class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        while l < r - 1:
            m = (l + r) // 2
            if nums[m] == target:
                return m
            
            if nums[m] < nums[r]:
                if nums[m] <= target <= nums[r]:
                    l = m
                else:
                    r = m
            else:
                if nums[r] < target < nums[m]:
                    r = m
                else:
                    l = m
        
        if nums[l] == target:
            return l
        if nums[r] == target:
            return r
        
        return -1
            