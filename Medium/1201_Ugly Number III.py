class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        """
        Thought:
        - Goal: Find the nth positive integer that is divisible by a, b, or c.
        - Idea: Use binary search on the answer space. For any given number `x`, we can
            count how many ugly numbers are less than or equal to `x` in O(1) time using
            the Inclusion-Exclusion Principle. Since the count is monotonically
            non-decreasing with `x`, binary search can efficiently find the smallest `x`
            whose count is at least `n`.
        - Steps:
            1. Precompute the least common multiples: lcm(a, b), lcm(a, c), lcm(b, c), and lcm(a, b, c).
            2. Define the binary search range: `left = min(a, b, c)` and `right = left * n`.
            3. While `left < right`, compute `mid` and count ugly numbers <= `mid` via
                Inclusion-Exclusion: `mid//a + mid//b + mid//c - mid//ab - mid//ac - mid//bc + mid//abc`.
            4. If `count >= n`, narrow the search space to `[left, mid]` (`right = mid`);
                otherwise, narrow it to `[mid + 1, right]` (`left = mid + 1`).
            5. Return `left` once the search space converges.
        - Time Complexity: O(log(n * min(a, b, c)) + log(max(a, b, c)))
        - Space Complexity: O(1)
        """
        lcm_ab = math.lcm(a, b)
        lcm_ac = math.lcm(a, c)
        lcm_bc = math.lcm(b, c)
        lcm_abc = math.lcm(a, b, c)

        def count_ugly(x: int) -> int:
            return (
                x // a + x // b + x // c
                - x // lcm_ab - x // lcm_ac - x // lcm_bc
                + x // lcm_abc
            )

        left = min(a, b, c)
        right = left * n

        while left < right:
            mid = (left + right) // 2
            if count_ugly(mid) >= n:
                right = mid
            else:
                left = mid + 1

        return left
