class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        ndict = {}
        for i in range(len(nums)):
            if nums[i] not in ndict:
                ndict[nums[i]] = 1
            else:
                return True
        return False
        