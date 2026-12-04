# Character Counting（最优解）
# 时间O(m × n)
# 空间O(m)
from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)

        for s in strs:
            count = [0] * 26

            for c in s:
                count[ord(c) - ord('a')] += 1
             # ord() 是 Python 的内置函数，用于获取字符对应的 Unicode 编码。     
            res[tuple(count)].append(s)
            # Dictionary 的 key 必须是 Hashable（可哈希的）

        return list(res.values())