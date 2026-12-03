class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        output_lst = []
        visited_lst = []

        for i in range(len(strs)):
            if strs[i] in visited:
                continue

            curr_anagram_lst = []
            curr_anagram_lst.append(strs[i])

            curr_anagram_dict = {}

            for letter in strs[i]:
                if letter in curr_anagram_dict:
                    curr_anagram_dict[letter] += 1
                else:
                    curr_anagram_dict[letter] = 1

            for k in range(len(strs)):
                if i == k:
                    continue

                k_anagram_dict = {}

                for letter in strs[k]:
                    if letter in k_anagram_dict:
                        k_anagram_dict[letter] += 1
                    else:
                        k_anagram_dict[letter] = 1

                if k_anagram_dict == curr_anagram_dict:
                    curr_anagram_lst.append(strs[k])
                    visited.append(strs[k])

            output_lst.append(curr_anagram_lst)

        return output_lst




