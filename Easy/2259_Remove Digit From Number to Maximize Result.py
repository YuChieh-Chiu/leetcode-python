class Solution:
    def removeDigit(self, number: str, digit: str) -> str:
        """
        Thought:
        - Goal: Remove exactly one occurrence of `digit` from `number` to maximize the resulting decimal value.
        - Idea: Generate every possible resulting string by removing each occurrence of `digit` one by one, then select the largest one.
        - Steps:
            1. Iterate through `number` to find every index where the character equals `digit`.
            2. For each match, slice and concatenate the prefix and suffix to form a candidate string, and store it in a list.
            3. Find and return the maximum value among all candidate strings.
        - Time Complexity: O(N^2), where N is the length of `number`.
        - Space Complexity: O(N^2) to store all candidate strings (can be reduced to O(N) if tracking the maximum on the fly).
        """

        results = []
        for i, ch in enumerate(number):
            if ch == digit:
                results.append(number[:i] + number[i + 1 :])

        return max(results)
