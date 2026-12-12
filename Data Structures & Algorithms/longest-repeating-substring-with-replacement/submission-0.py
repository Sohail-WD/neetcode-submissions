class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        freq = {}
        max_freq = 0
        longest = 0

        for right in range(len(s)):

            if s[right] not in freq:
                freq[s[right]] = 0
            freq[s[right]] += 1

            max_freq = max(max_freq,freq[s[right]])

            

            while (right - left + 1) - max_freq > k:
                freq[s[left]] -= 1
                left += 1
            
            longest = max(right - left + 1,longest)

        return longest

        
        