class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        length = len(piles)
        if length == h:
            return max(piles)
        if max(piles) == 0:
            return 0

        def check(rate):
            if rate == 0:
                    return 0
            hours = 0
            for bananas in piles:
                hours += math.ceil(bananas / rate)
            
            return hours <= h

        l, r = 0, max(piles)
        while l < r: 
            mid = l + ((r - l) // 2)
            if check(mid):
                r = mid
            else:
                l = mid + 1
        
        return l
        
        