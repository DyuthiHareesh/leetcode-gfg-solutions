class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        freq={}
        n=len(nums)

        for num in nums:
            freq[num]=freq.get(num,0)+1
        
        for num in freq:
            if freq[num]>n/2:
                return num


OR



  # Count frequencies
        for i in range(len(nums)):
            freq[nums[i]] = freq.get(nums[i], 0) + 1

        # Find majority element
        for num in freq:
            if freq[num] > n // 2:
                return num