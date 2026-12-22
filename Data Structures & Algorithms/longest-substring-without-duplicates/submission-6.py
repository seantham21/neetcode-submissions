class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0, 0
        lastseen = {}
        res = 0

        while r < len(s):
            if s[r] not in lastseen:
                lastseen[s[r]] = r
            else:
                l = max(l, lastseen[s[r]] + 1)
                lastseen[s[r]] = r

            res = max(res, r - l + 1)
            r += 1

        return res
