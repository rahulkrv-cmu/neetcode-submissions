class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for i in range(len(nums)):
            count[nums[i]] = count.get(nums[i], 0) + 1
        cntList = sorted(list(count.items()), key = lambda t: t[1], reverse = True)
        res = []
        for i in range(k):
            res.append(cntList[i][0])
        return res