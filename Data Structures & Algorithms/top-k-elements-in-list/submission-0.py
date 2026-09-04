class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        num_dict = defaultdict(int)

        for num in nums:
            num_dict[num] += 1

        result = dict(sorted(num_dict.items(), key=lambda item: item[1], reverse=True)).keys()
        
        return list(result)[0:k]
