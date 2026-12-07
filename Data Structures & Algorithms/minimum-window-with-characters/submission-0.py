class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if not s or not t:
            return ""

        # Count the frequency of characters in t
        freq = {}

        for c in t:
            freq[c] = freq.get(c, 0) + 1

        # Initialise variables
        have = 0
        need = len(freq)

        window = {}

        left = 0
        res = [-1, -1]
        res_len = float('inf')

        # Expand the sliding window
        for right in range(len(s)):

            c = s[right]

            window[c] = window.get(c, 0) + 1

            # Check if a required character is satisfied
            if c in freq and window[c] == freq[c]:
                have += 1

            # Shrink the window while it is valid
            while have == need:

                # Update the minimum window
                if right - left + 1 < res_len:
                    res = [left, right]
                    res_len = right - left + 1

                # Remove the leftmost character
                l = s[left]
                window[l] -= 1

                # Check if removing it makes the window invalid
                if l in freq and window[l] < freq[l]:
                    have -= 1

                left += 1

        # Return the minimum substring
        l, r = res

        return s[l:r+1] if res_len != float('inf') else ""