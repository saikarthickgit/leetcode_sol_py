class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        temp=""
        n=len(words)
        for i in range(0,n):
            temp+=words[i]
            if temp==s:
                return True
        return False