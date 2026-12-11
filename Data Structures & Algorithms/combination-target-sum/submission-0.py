class Solution:
    def search(self, idx, currSum, currArr, nums, target):
        # base case
        if currSum > target or idx >= len(nums):
            return None
        elif currSum == target:
            return [currArr]

        # recursive cases
        ret = []
        currSum += nums[idx]
        currArr.append(nums[idx])
        addSelf = self.search(idx, currSum, currArr[:], nums, target)
        if addSelf: ret += addSelf

        currSum -= currArr.pop()
        addNext = self.search(idx+1, currSum, currArr[:], nums, target)
        if addNext: ret += addNext

        return ret

    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ret = self.search(0, 0, [], nums, target)
        return ret