class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        output_lst = []
        master_dict = {}

        for word in strs:
            curr_dict = [0] * 26

            for letter in word:
                curr_dict[ord(letter) - 97] += 1

            tup_curr_dict = tuple(curr_dict)

            if tup_curr_dict in master_dict:
                master_dict[tup_curr_dict].append(word)
            else:
                master_dict[tup_curr_dict] = [word]

        for value in list(master_dict.values):
            output_lst.append(value)

        return output_lst






