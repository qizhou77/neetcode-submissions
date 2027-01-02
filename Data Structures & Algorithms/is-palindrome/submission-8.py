#Palindrome 具有对称性（Symmetry）
#双指针进行比较，节省空间，变O（1）

#最直接的思路：

# 1. 过滤所有非字母数字字符。
# 2. 将所有字符转换为小写。
# 3. 创建反转后的字符串。
# 4. 比较两个字符串是否相等。

# 注意：虽然原始字符串不能为空，但过滤非字母数字字符之后，可能得到空字符串（Empty String）。
#s = "!!!" ——> True
class Solution:
    def isPalindrome(self, s: str) -> bool:
        newstr = []
        for c in s:
            if c.isalnum():
                newstr.append(c.lower())
        
        return newstr == newstr[::-1]
        