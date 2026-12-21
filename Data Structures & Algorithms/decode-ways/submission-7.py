class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)

        prev1 = 1  # dp[0]
        prev2 = 0  # Placeholder, not used in first iteration

        for i in range(1, n + 1):
            curr = 0

            # Decode one digit
            if s[i - 1] != "0":
                curr += prev1

            # Decode two digits
            if i >= 2 and 10 <= int(s[i - 2:i]) <= 26:
                curr += prev2

            # Shift variables for next iteration
            prev2 = prev1
            prev1 = curr

        return prev1