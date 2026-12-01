class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        if n == 2:
            return max(nums[0], nums[1])
        
        #assume house 0 is robbed
        back = nums[0]
        mid = nums[0]
        front = -1

        for i in range(2, n-1):
            front = max(back + nums[i], mid)
            back = mid
            mid = front
        
        with_0 = front

        #assume house 0 isn't robbed
        back = 0
        mid = nums[1]

        for i in range(2, n):
            front = max(back + nums[i], mid)
            back = mid
            mid = front
        
        without_0 = front

        return max(with_0, without_0)



        
