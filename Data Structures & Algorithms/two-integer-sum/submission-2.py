class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = {}
        for i in range(len(nums)):
            A = target - nums[i]
            if A in d:
                return [d[A],i]
            d[nums[i]] = i     

        