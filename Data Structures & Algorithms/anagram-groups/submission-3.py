# Anagram 指的是字符种类和出现次数完全相同，但排列顺序可以不同的字符串。
# Sorting（排序法）
# 时间O(m × n log n)
# 空间O(m × n)
# m：字符串的数量。
# n：最长字符串的长度（复杂度通常假设 n ≥ 1）。
# 两种方法都使用 Hash Map，唯一的核心区别是 如何设计 key。
from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        # 创建一个 Dictionary，当访问不存在的 key 时，自动创建一个空 List。

        for s in strs:
            sortedS = ''.join(sorted(s))
        # sorted() 返回的是 List，而 join() 将 List 中的字符连接成 String。
        # 因为 List 不能直接作为 Dictionary 的 key，所以这里将它转换成 String。
            res[sortedS].append(s)

        return list(res.values())