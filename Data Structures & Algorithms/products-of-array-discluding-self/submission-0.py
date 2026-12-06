class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []

        for i in range(len(nums)):
            curr_output = 1
            for k in range(len(nums)):
                if i == k:
                    continue

                curr_output *= nums[k]
            output.append(curr_output)

        return output

