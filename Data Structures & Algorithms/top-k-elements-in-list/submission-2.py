class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        n = len(nums)
        for i in range(n):
            count[nums[i]] = count.get(nums[i], 0) + 1

        order = [[] for _ in range(n)]
        for t in count.items():
            order[t[1] - 1].append(t[0])
        
        res = []
        kay = k
        for i in range(n-1, -1, -1):
            if order[i]:
                for j in range(len(order[i])):
                    res.append(order[i][j])
                    kay -= 1
            if kay == 0:
                break

        return res