class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""
        
        sfreq, tfreq = {}, {}
        for item in t:
            tfreq[item] = tfreq.get(item, 0) + 1
        
        res = ""
        l = 0
        r = 0
        matches = 0

        for r in range(len(s)):
            if s[r] in tfreq:
                sfreq[s[r]] = sfreq.get(s[r], 0) + 1

                if sfreq[s[r]] == tfreq[s[r]]:
                    matches += 1
               
            while matches == len(tfreq.keys()):
                current = s[l:r + 1]
                res = current if not res or len(current) < len(res) else res
                if s[l] in sfreq:
                    sfreq[s[l]] = sfreq.get(s[l]) - 1
                    if sfreq[s[l]] < tfreq[s[l]]:
                        matches -= 1
                l += 1
        return res