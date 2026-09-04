class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        """
        SOLUTION:
            
            1. SORTING:
            act, cat → act, act -> GROUP THEM
            stop, pots, tops → stop, stop, stop → GROUP THEM
            {
                act: act, cat, 
                stop: stop, pots, tops
            }
            1. Initialize a Dict to contain anagrams
            2. Loop through out list
            3. sort the word and insert into dict → 0(m)
            4. Iterate through dict values and append
            to output
            →→ TIME: 0(n + mlog(m)); SPACE: 0(n)
            
            
            2. HASHING:
            1. Initialize a Dict to contain anagrams
            2. Loop through our list
            3. Iterate through word and keep count →> [0]*26
            4. Iterate through dict values and append to output
            → TIME: 0(n + m); SPACE: 0(n)
        
        """

        anagrams_dict = defaultdict(list)

        for word in strs:
            count = [0]*26
            for letter in word:
                count[ord(letter) - ord('a')] += 1
            
            key = tuple(count)
            anagrams_dict[key].append(word)

        
        return[word_list for word_list in anagrams_dict.values()]

        

            

