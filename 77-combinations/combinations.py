class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        sol = []
        def backtrack(i,res=[]):
            if len(res) == k:
                sol.append(res.copy())
                return

            if i > n:
                return

            for j in range(i,n + 1):
                res.append(j)
                backtrack(j+1)
                res.pop()

        backtrack(1)
        return sol
