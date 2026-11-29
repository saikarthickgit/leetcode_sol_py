from collections import defaultdict

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        max_freq = 0
        a = defaultdict(int)

        for right in range(len(s)):
            a[s[right]] += 1
            max_freq = max(max_freq, a[s[right]])

            # If invalid, shift the window by 1 (no need to shrink further)
            if (right - left + 1) - max_freq > k:
                a[s[left]] -= 1
                left += 1

        return len(s) - left