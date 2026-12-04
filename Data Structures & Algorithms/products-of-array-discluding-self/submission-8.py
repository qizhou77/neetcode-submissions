class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)

        prefix = [1] * n
        suffix = [1] * n

        # 1. 左边所有元素的乘积
        '''for i in range(1, n):
            prefix[i] = prefix[i - 1] * nums[i - 1]'''

        for i in range(0,n-1):
            prefix[i+1] = prefix[i] *nums[i]

        # 2. 右边所有元素的乘积
        '''for i in range(n - 2, -1, -1):
            suffix[i] = suffix[i + 1] * nums[i + 1]'''

        for i in range(n - 1, 0, -1):
            suffix[i - 1] = suffix[i] * nums[i]

        # 3. 左边乘积 × 右边乘积
        output = []

        for i in range(n):
            output.append(prefix[i] * suffix[i])

        return output