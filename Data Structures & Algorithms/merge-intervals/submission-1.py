class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        res = []
        intervals.sort()

        i = 0
        j = 1
        low = intervals[0][0]
        high = intervals[0][1]
        while j < len(intervals):
            print(intervals[i])
            if intervals[j][0] <= high:
                low = intervals[j][0] if intervals[j][0] < low else low
                high = intervals[j][1] if intervals[j][1] > high else high
            else:
                res.append([low, high])
                i = j
                low = intervals[i][0]
                high = intervals[i][1]

            j += 1

        if i != j:
            res.append([low, high])

        return res