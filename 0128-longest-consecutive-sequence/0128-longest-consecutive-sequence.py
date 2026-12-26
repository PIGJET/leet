class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        seen = set(nums)
        ans = 0
        for i in seen:
            if i - 1 not in seen:
                length = 1 
                while i +1 in seen:
                    i +=1
                    length+=1
                    
                ans = max(ans, length)
                    
        return ans 
            
