class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        


        """
        Iterate though nums list
        keep count of elements in a dictionary with number as key and count as value
        sort the dictionary based on values in reverse order
        return the top k out of sorted.
        """
        # =========Solution 1:==========
        # num_dict = defaultdict(int)
        # for num in nums:
        #     num_dict[num] += 1
        # result = dict(sorted(num_dict.items(), key=lambda item: item[1], reverse=True)).keys()
        # return list(result)[0:k]

        # ========= Solution 2:=========
        num_dict = {}
        freq = [[] for i in range(len(nums)+1)]
        
        for num in nums:
            num_dict[num] = num_dict.get(num, 0) + 1

        for n, c in num_dict.items():
            freq[c].append(n)

        result = []
        for i in range(len(freq) - 1, 0, -1):
            for n in freq[i]:
                result.append(n)
                if len(result) == k:
                    return result

