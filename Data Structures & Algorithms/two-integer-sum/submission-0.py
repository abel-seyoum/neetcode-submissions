class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        master = {}

        for i in range(len(nums)):
            guess = target - nums[i]

            if guess in master:
                return [master[guess], i]
            else:
                master[nums[i]] = i

        return []
        