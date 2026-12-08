class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = Counter(t)
        window = Counter()
        
        have = 0
        required = len(need)  # Number of unique characters we need to match
        
        left = 0
        best_len = float("inf")
        best_left = 0

        for right in range(len(s)):
            # 1. Expand: Add the right character
            char = s[right]
            window[char] += 1

            # Did we just reach the exact count needed for this character?
            if char in need and window[char] == need[char]:
                have += 1

            # 2. Shrink: While all unique characters meet their required counts
            while have == required:
                # Record just the length and start index (no slow string slicing!)
                current_len = right - left + 1
                if current_len < best_len:
                    best_len = current_len
                    best_left = left

                # Remove the left character and move left forward
                left_char = s[left]
                window[left_char] -= 1
                if left_char in need and window[left_char] < need[left_char]:
                    have -= 1
                
                left += 1

        # Slice the string only ONCE at the end
        if best_len == float("inf"):
            return ""
        return s[best_left : best_left + best_len]