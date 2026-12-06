class Solution:

    def encode(self, strs: List[str]) -> str:
        output = ""
        for word in strs:
            output += str(len(word)) + "#" + word
        return output

    def decode(self, s: str) -> List[str]:
        output = []

        i = 0
        while i < len(s):
            word = ""
            j = i

            #this gets the number
            while s[j] != '#':
                j += 1

            number = int(s[i:j])

            word += s[j + 1:j + number + 1]
            output.append(word)
            i = j + number + 1

        return output

            


