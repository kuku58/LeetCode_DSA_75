class Solution(object):
    def groupAnagrams(self, strs):
        anagrams_dict = defaultdict(list)

        for word in strs:
            count = [0] * 26
            for letter in word:
                count[ord(letter) - ord("a")] += 1


            key = tuple(count)
            anagrams_dict[key].append(word)
        return anagrams_dict.values()
