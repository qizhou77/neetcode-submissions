class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1

        while l < r:

            # Skip non-alphanumeric characters
            while l < r and not s[l].isalnum():
                l += 1

            while l < r and not s[r].isalnum():
                r -= 1

            # Compare valid characters
            if s[l].lower() != s[r].lower():
                return False

            # Move both pointers inward
            l += 1
            r -= 1

        return True