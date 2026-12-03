class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        for num in nums:
            for check in nums:
                if check == nums:
                    return True

        return False
         