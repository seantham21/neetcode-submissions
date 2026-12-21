class Solution:
    def numDecodings(self, s: str) -> int:
        length = len(s)
        memo = [None for _ in range(length)]

        def dp(i):
            if i == -1:
                return 1

            if memo[i] is not None:
                return memo[i]

            res = 0

            # Decode one digit
            if s[i] != "0":
                res += dp(i - 1)

            # Decode two digits
            if i > 0 and 10 <= int(s[i - 1:i + 1]) <= 26:
                res += dp(i - 2)

            memo[i] = res
            return memo[i]

        return dp(length - 1)