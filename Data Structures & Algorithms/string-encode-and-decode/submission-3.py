
class Solution:

    def encode(self, strs: list[str]) -> str:
        res = []

        for s in strs:
            # Append length, delimiter and content
            res.append(str(len(s)))
            res.append("#")
            res.append(s)

        return "".join(res)

    def decode(self, s: str) -> list[str]:
        res = []
        i = 0

        while i < len(s):
            j = i

            # Find the delimiter
            while s[j] != "#":
                j += 1

            # Parse the length
            length = int(s[i:j])

            # Find the content boundaries
            i = j + 1
            j = i + length

            # Extract the original string
            res.append(s[i:j])

            # Move to the next segment
            i = j

        return res
