# | Solution          | Time Complexity           | Auxiliary Space |
# | ----------------- | ------------------------- | --------------- |
# | Hash Set（Optimal） | O(n) average              | O(n)            |
# | Hash Map          | O(n) average              | O(n)            |
# | Sorting           | O(n log n)                | O(n) in Python  |
# | Brute Force       | O(n²) average worst-input | O(n)            |

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        longest = 0

        for num in numSet:
            # Check whether num is a starting point
            if (num - 1) not in numSet:
                length = 1

                # Extend the consecutive sequence
                while (num + length) in numSet:
                    length += 1

                longest = max(longest, length)

        return longest