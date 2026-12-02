class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # key: num in list, value: index
        visited_dict = {}

        for i in range(len(nums)):
            goal_num = target - nums[i]

            if goal_num in visited_dict:
                return [visited_dict[goal_num], i]

            visited_dict[nums[i]] = i