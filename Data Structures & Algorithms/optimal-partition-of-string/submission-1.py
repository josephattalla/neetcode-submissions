class Solution:
    def partitionString(self, s: str) -> int:
        partitions = [set()]
        
        for c in s:
            if c in partitions[-1]:
                partitions.append(set())
            partitions[-1].add(c)

        return len(partitions)