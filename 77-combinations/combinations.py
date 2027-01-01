class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        sol = []
        def backtrack(i,res=[]):
            if len(res) == k:
                sol.append(res.copy())
                return

            if i > n:
                return

            res.append(i)
            backtrack(i+1)
            res.pop()
            backtrack(i+1)

        backtrack(1)
        return sol
