class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        master_dict = {}

        for num in nums:
            if num in master_dict:
                return True
            else:
                master_dict[num] = num

        return False
         