class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: x[0])
        count = 0
        for i in range(len(intervals) - 2, -1, -1):
            lstart, lend = intervals[i]
            rstart, rend = intervals[i + 1]
            if lend > rstart:
                 count += 1
                 intervals.pop(i)
        
        return count