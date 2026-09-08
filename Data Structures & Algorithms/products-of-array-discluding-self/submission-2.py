class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        """
        array =[1, 2, 3, 4]
        prefix=[1, 1, 2, 6]
        suffix=[24,12,4,1]
        result = [24*1, 12*1, 4*2, 6*1]
        """

        # prefix = [1]
        # suffix = [1]
        # for i in range(len(nums)-1):
        #     prefix.append(prefix[i]*nums[i])
        #     suffix.append(suffix[i]*nums[-i-1])

        # result = [prefix[i]*suffix[len(nums)-i-1] for i in range(len(nums))]
        # return result

        # Without Extra Memory:
        # Saving Prefix in result and multiplying the suffix in result inplace.
        result = [1]
        for i in range(len(nums)-1):
            result.append(result[i]*nums[i])

        suffix = 1
        for i in range(len(nums)-1, -1, -1):
            result[i] = result[i] * suffix
            suffix = suffix * nums[i]
        return result


