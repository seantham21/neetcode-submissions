class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        seen = set(wordDict)
        memo = [None] * len(s)

        def dp(i):
            if i < -1: 
                return False
            if i == -1:
                return True
            if memo[i] is not None:
                return memo[i]
            
            curr = ""
            avail = []
            idx = i
            while idx >= 0:
                curr = s[idx] + curr
                if curr in seen:
                    avail.append(curr)
                
                idx -= 1                
            
            for word in avail:
                if dp(i - len(word)):
                    memo[i] = True
                    return memo[i]
            memo[i] = False
            return memo[i]
        
        return dp(len(s) - 1)