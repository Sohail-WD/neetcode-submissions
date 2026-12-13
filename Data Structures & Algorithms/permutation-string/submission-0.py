class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        freq_s1 = {}
        for i in s1:
            if i not in freq_s1:
                freq_s1[i] = 1
            else:
                freq_s1[i] += 1

        window_size = len(s1)
        freq_window = {}

        for j in range(0,window_size):
            if s2[j] not in freq_window:
                freq_window[s2[j]] = 1
            else:
                freq_window[s2[j]] += 1

            if freq_window == freq_s1:
                return True

        for k in range(window_size,len(s2)):
            outgoing_index = k - window_size
            freq_window[s2[outgoing_index]] -= 1
            
            if freq_window[s2[outgoing_index]] == 0:
                del freq_window[s2[outgoing_index]]
            if s2[k] not in freq_window:
                freq_window[s2[k]] = 1
            else:
                freq_window[s2[k]] += 1

            if freq_window == freq_s1:
                return True

        
        return False

            
            






        