class Solution:
    def secondHighest(self, s: str) -> int:
        d=set()
        for ch in s:
            if ch.isdigit():
                d.add(int(ch))
        d=sorted(d,reverse=True)
        return d[1] if len(d)>=2 else -1