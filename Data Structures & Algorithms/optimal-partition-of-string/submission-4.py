class Solution:
    def partitionString(self, s: str) -> int:
        partition = 0
        count = 1
        
        for c in s:
            pos = ord(c) - ord('a')
            print(pos)
            if partition & 1 << pos:
                partition = 0
                count += 1
            partition |= 1 << pos

        return count