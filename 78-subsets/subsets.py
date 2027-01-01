class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        res = []

        def backtrack(ind,curr=[]):
            if ind >= len(nums):
                res.append(curr.copy())
                return

            curr.append(nums[ind])
            backtrack(ind+1,curr)
            curr.pop()
            backtrack(ind+1,curr)
        
        backtrack(0)
        return res