class Solution:
    def partitionString(self, s: str) -> int:
        partition = set()
        count = 1
        
        for c in s:
            if c in partition:
                partition = set()
                count += 1
            partition.add(c)

        return count