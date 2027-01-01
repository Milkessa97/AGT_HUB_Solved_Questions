class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        res = []

        def backtrack(ind,curr=[]):
            res.append(curr.copy())

            for i in range(ind,len(nums)):
                curr.append(nums[i])
                backtrack(i+1,curr)
                curr.pop()
        
        backtrack(0)
        return res