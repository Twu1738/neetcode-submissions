class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""

        sfreq, tfreq = {}, {}
        for item in t:
            tfreq[item] = tfreq.get(item, 0) + 1

        need = len(tfreq)          # store once instead of recalculating every loop
        res = (-1, -1)
        resLen = float("inf")      # best length so far; inf = nothing found yet
        l = 0
        matches = 0

        for r in range(len(s)):
            c = s[r]
            if c in tfreq:
                sfreq[c] = sfreq.get(c, 0) + 1
                if sfreq[c] == tfreq[c]:
                    matches += 1

            while matches == need:
                if r - l + 1 < resLen:    # compare against the stored length
                    res = (l, r)
                    resLen = r - l + 1

                left = s[l]
                if left in tfreq:
                    sfreq[left] -= 1      # key definitely exists, so no .get()
                    if sfreq[left] < tfreq[left]:
                        matches -= 1
                l += 1

        return s[res[0]:res[1] + 1] if resLen != float("inf") else ""