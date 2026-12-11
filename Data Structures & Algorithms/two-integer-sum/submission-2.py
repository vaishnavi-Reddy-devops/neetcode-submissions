class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        hashmap = dict()
        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in hashmap:
                return [hashmap[diff],i]
            hashmap[nums[i]] = i
obj = Solution()
nums = [3,4,5,6]
target = 7
obj.twoSum(nums, target)
