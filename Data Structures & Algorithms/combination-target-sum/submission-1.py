class Solution:

    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def dfs(i, currArr, total):
            # base case
            if total == target:
                res.append(currArr[:])
                return
            elif i >= len(nums) or total > target:
                return

            # recursive cases
            currArr.append(nums[i])
            dfs(i, currArr, total + nums[i])
            currArr.pop()
            dfs(i + 1, currArr, total)
            return

        dfs(0, [], 0)

        return res