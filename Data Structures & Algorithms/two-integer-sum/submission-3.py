#时间复杂度 O(n)
#空间复杂度 O（n）
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prevMap = {}

        '''等价enumerate（nums）
        for i in range(len(nums)):
                n = nums[i]
        '''
        for i, n in enumerate(nums): # i 默认从 0 开始，每次迭代自动增加 1。
            diff = target - n #直接计算要寻找的数，Complement（补数）

            if diff in prevMap:
                return [prevMap[diff], i] #找到return 结束整个循环

            prevMap[n] = i #没有找到，存储当前数字