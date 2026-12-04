'''给你一个整数数组 nums，你需要返回一个新的数组 output。

对于 output 中的每一个位置 i，它的值应该等于：

原数组中除了 nums[i] 这个位置以外，其他所有元素的乘积。

注意是排除当前位置的元素，不是排除所有与它数值相同的元素。
索引 i	排除的元素	剩下的数字相乘	output[i]
0	nums[0] = 1	2 × 4 × 6	48
1	nums[1] = 2	1 × 4 × 6	24
2	nums[2] = 4	1 × 2 × 6	12
3	nums[3] = 6	1 × 2 × 4	8

'''
#注意ZeroDivisionError 0//0的情况 
# 核心思路：Prefix Product + Suffix Product
# 除了当前位置以外的所有元素，可以分成两组：当前位置左边的元素，以及当前位置右边的元素。



class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod, zero_cnt = 1, 0
        for num in nums:
            if num:
                prod *= num
            else:
                zero_cnt +=  1
        if zero_cnt > 1: return [0] * len(nums)

        res = [0] * len(nums)
        for i, c in enumerate(nums):
            if zero_cnt: res[i] = 0 if c else prod
            else: res[i] = prod // c
        return res