class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        temp=[]
        maxi=0
        l=0
        r=0
        for i in range(0,len(s)):
            if s[i] in temp:
                idx=temp.index(s[i])
                temp=temp[idx+1:]
            temp.append(s[i])
            maxi = max(maxi, len(temp))
          
        return maxi


        