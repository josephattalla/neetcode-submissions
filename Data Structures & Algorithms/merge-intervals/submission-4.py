class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()

        merged = []
        merged.append(intervals[0])
        for i in range(1, len(intervals)):
            if intervals[i][0] <= merged[-1][1]:
                merged[-1][1] = max(intervals[i][1], merged[-1][1])
                merged[-1][0] = min(intervals[i][0], merged[-1][0])
            else: merged.append(intervals[i])

        return merged