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
        
        s_freq = {}
        t_freq = {}
        
        for char in s: 
            s_freq[char] = s_freq.get(char, 0) + 1

        for char in t:
            t_freq[char] = t_freq.get(char, 0) + 1
        
        return s_freq == t_freq
