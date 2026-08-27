class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        else:
            map_dict = {}
            for i in range(len(s)):
                map_dict[s[i]] = map_dict.get(s[i], 0) + 1
                map_dict[t[i]] = map_dict.get(t[i], 0) - 1 

            return all(value == 0 for value in map_dict.values())