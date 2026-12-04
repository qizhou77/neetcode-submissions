# Min-Heap（小根堆）
# 我们只想保留出现次数最高的 k 个元素，所以每当 Heap 中的元素超过 k 个，就删除频率最低的那个。
# Heap（堆）是一种基于 Complete Binary Tree（完全二叉树）的数据结构。

# Heap Operation       | Time Complexity
# ---------------------|----------------
# heap[0]              | O(1)
# heapq.heappush()     | O(log n)
# heapq.heappop()      | O(log n)
# heapq.heapify()      | O(n)
#
# heappush: Insert an element
# heappop:  Remove and return the smallest element
# heapify:  Convert an existing list into a heap
# 默认小根堆用法，换成大根堆 传统的 Python 刷题方法是将所有数字取负数，利用 Min-Heap 模拟 Max-Heap。
import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}

        for num in nums:
            count[num] = 1 + count.get(num, 0)

        heap = []

        for num in count.keys(): #可以简化 for num in count:因为默认key
            heapq.heappush(heap, (count[num], num)) #Python 会优先比较 Tuple 的第一个元素，因此 Heap 会根据 frequency 判断大小。

            if len(heap) > k:
                heapq.heappop(heap)

        res = []

        for i in range(k):
            res.append(heapq.heappop(heap)[1])

        return res
        