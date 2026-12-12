class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        non_overlapping = [intervals[0]]
        for i in range(1, len(intervals)):
            if non_overlapping[-1][1] <= intervals[i][0]:
                non_overlapping.append(intervals[i])
            else:
                non_overlapping[-1][1] = min(non_overlapping[-1][1], intervals[i][1])

        print(intervals)
        print()
        print(non_overlapping)

        return len(intervals) - len(non_overlapping) 