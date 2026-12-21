class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        memo = [[-1] * n for _ in range(m)]
        memo[0][0] = 1

        for i in range(m):
            for j in range(n):
                if i == 0 and j == 0:
                    continue
                res = 0
                if i > 0:
                    res += memo[i - 1][j]
                if j > 0:
                    res += memo[i][j - 1]
                memo[i][j] = res
        
        return memo[m - 1][n - 1]