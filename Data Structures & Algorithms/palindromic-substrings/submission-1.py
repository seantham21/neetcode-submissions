class Solution:
    def countSubstrings(self, s: str) -> int:
        length = len(s)
        memo = [[None]*length for i in range(length)]

        def dp(i, j): # substrings ending at index i
            if i < 0 or j >= length: 
                return False
            if i >= j:
                return True
            if memo[i][j] != None:
                return memo[i][j]
            
            if s[i] == s[j]:
                memo[i][j] = dp(i + 1, j - 1)
            else:
                memo[i][j] = False
            
            return memo[i][j]
        
        count = 0
        for i in range(length):
            for j in range(i, length, 1):
                if dp(i, j):
                    count += 1

        return count
                
        