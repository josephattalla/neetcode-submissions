class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        candidates.sort()

        def dfs(i, currArr, total):
            if total == target:
                res.append(currArr[:])
                return
            elif i >= len(candidates) or total > target:
                return

            currArr.append(candidates[i])
            dfs(i+1, currArr, total+candidates[i])
            currArr.pop()

            curr = candidates[i]
            while i < len(candidates) and candidates[i] == curr:
                i += 1
            dfs(i, currArr, total)

            return

        dfs(0, [], 0)
        return res