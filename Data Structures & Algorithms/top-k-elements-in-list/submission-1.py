class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #key: count, value: 
        freq_dict = {}

        count_dict = {}

        for num in nums:
            if num in freq_dict:
                freq_dict[num] += 1
            else:
                freq_dict[num] = 1

        for i in range(len(nums)):
            count_dict[i + 1] = []

        for key, value in freq_dict.items():
            count_dict[value].append(key)
            
        output_lst = []

        for lst in list(reversed(count_dict.values())):
            if len(lst) == 0:
                continue
            for num in lst:
                if len(output_lst) == k:
                    return output_lst
                else:
                    output_lst.append(num)

            if len(output_lst) == k:
                return output_lst

