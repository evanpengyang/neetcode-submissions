class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        order = set(nums)
        res = 0

        for num in nums:
            curr, streak = num, 0

            if (curr - 1) not in order:
                while curr in order:
                    curr += 1
                    streak += 1
                    res = max(res, streak)
        
        return res