class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        prev_end = intervals[0][1]
        removals = 0
        for i in range(1, len(intervals)):
            if prev_end > intervals[i][0]:
                removals += 1
                prev_end = min(prev_end, intervals[i][1])
            else:
                prev_end = intervals[i][1]

        return removals