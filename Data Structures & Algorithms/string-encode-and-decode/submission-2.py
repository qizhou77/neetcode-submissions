
# 5#hello5#world6#python
            
# Length-Prefix Encoding（长度前缀编码）。
'''一、Codec 类到底是什么？
Codec = Coder / Decoder（编解码器），在编程中指负责编码和解码的组件。
这里的 Codec 不是 Python 的特殊关键字，只是程序员给类起的名字。
'''
class Solution:

    def encode(self, strs: List[str]) -> str: 
        res =[]
        for s in strs: 
            res.append(str(len(s)))
            res.append('#')
            res.append(s)
        return "".join(res)

    def decode(self, s: str) -> List[str]:
        i = 0
        res = []
        while i < len(s): 
            j = i
            while s[j] != "#": 
                j += 1
            length = int(s[i:j])
            i = j+1 
            j = i+length
            res.append(s[i:j])
            i=j
        
        return res