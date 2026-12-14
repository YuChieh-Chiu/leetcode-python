class Solution:
    def targetIndices(self, nums: list[int], target: int) -> list[int]:
        """
        Thought:
        - Goal: Return a list of all indices where `target` appears after sorting `nums` in non-decreasing order.
        - Idea: Sort the array first, then scan through it to collect every index whose element equals `target`. Since we iterate from left to right, the collected indices are naturally in increasing order.
        - Steps:
            1. Sort `nums` in non-decreasing order.
            2. Iterate through the sorted array using `enumerate()` to access both index and value.
            3. Collect the index whenever the current value equals `target`.
            4. Return the list of collected indices.
        - Time Complexity: O(n log n), where n is the length of `nums`, dominated by the sorting step.
        - Space Complexity: O(n), due to the temporary storage used by Python's built-in sort (and up to O(n) for the output list in the worst case).
        """
        target_list = []

        for i, num in enumerate(sorted(nums)):
            if num == target:
                target_list.append(i)

        return target_list
