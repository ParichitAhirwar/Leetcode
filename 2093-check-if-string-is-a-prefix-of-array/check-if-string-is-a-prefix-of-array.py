class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        ans=""
        for w in words:
            ans+=w
            if ans==s:
                return True
            if len(ans)>=len(s):
                return False
        return False