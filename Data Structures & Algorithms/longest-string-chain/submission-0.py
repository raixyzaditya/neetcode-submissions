class Solution:
    
    def longestStrChain(self, words: list[str]) -> int:
        words.sort(key=len)
        n = len(words)
        def check(w1,w2):
            if len(w1)-len(w2) != 1:
                return False
            p1,p2,allowed_addition = 0,0,1
            while True:
                if p2 == len(w2):
                    return True
                if w1[p1] != w2[p2]:
                    if allowed_addition > 0:
                        p1 = p1+1
                        allowed_addition -= 1
                    else:
                        return False
                else:
                    p1 += 1
                    p2 += 1
        prev = [0 for _ in range(n+1)]
        offset = 1
        for i in range(n-1,-1,-1):
            curr = [0 for _ in range(n+1)]
            for j in range(i-1,-2,-1):
                if j == -1 or check(words[i],words[j]):
                    a = 1 + prev[i+offset]
                    b = prev[j+offset]
                    curr[j+offset] = max(a,b)
                else:
                    curr[j+offset] = prev[j+offset]
            prev = curr
        return prev[-1+offset]
