class Solution(object):
    def longestCommonPrefix(self, strs):
        output = ''
        length =   min(map(len, strs)) 
        if(len(strs) == 1):
            return strs[0]
        elif (strs[0] == ''):
            return ''
    
        for i in range(length):
            my_char = strs[0][i]
            for words in strs:
                if my_char == words[i]:
                    my_char = words[i]
                else:
                    return output
            output += my_char

        return output
