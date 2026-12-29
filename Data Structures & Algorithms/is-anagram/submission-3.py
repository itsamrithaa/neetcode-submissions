class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        '''
        check if the length of s and t are equal only then 
        can they be anagrams of each other

        then store the frequency of char in s and t in separate maps
        compare and see if they are equal
        '''
        if len(s) != len(t):
            return False
        
        s_freq, t_freq = {}, {}
        
        for i in range(len(s)): 
            s_freq[s[i]] = s_freq.get(s[i], 0) + 1
            t_freq[t[i]] = t_freq.get(t[i], 0) + 1
        
        return s_freq == t_freq
