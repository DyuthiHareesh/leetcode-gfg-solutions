class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:

        group={}
        for num in nums:
            if num in group:
                group[num]+=1
            else:
                group[num]=1
        sorted_items = sorted(
            group.items(),
            key = lambda x:x[1],
            reverse=True
        )

        return [x[0] for x in sorted_items[:k]]
        