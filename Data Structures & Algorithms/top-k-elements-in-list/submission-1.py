class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for x in nums:
            if x in count:
                count[x] += 1
            else:
                count[x] = 1

        pairs = []
        for t in count:
            pairs.append([count[t], t])

        pairs.sort()

        ans = []
        for i in range(1, k + 1):
            ans.append(pairs[len(pairs) - i][1])

        return ans
