class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        def lst_maker(word):
            lst = [0] * 26
            for char in word:
                pos = ord(char) - ord('a')
                lst[pos] += 1

            return tuple(lst)
        
        output = []
        master_dict = {}

        for word in strs:
            curr_lst = lst_maker(word)

            if curr_lst in master_dict:
                master_dict[curr_lst].append(word)
            else:
                master_dict[curr_lst] = [word]

        for key in master_dict.keys():
            output.append(master_dict[key])

        return output


    
    
        