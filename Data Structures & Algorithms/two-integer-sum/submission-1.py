class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Brute Force:
        # for i in range(len(nums)):
        #     for j in range(i, len(nums)):
        #         if nums[j] == target - nums[i]:
        #             return [i, j]
        # else:
        #     return []

        # Better:
        nums_dict = {}
        n = len(nums)
        for i in range(n):
            nums_dict[nums[i]] = i

        for i in range(n):
            diff = target - nums[i]
            if diff in nums_dict.keys() and i != nums_dict[diff]:
                return [i, nums_dict[diff]]  
            

        