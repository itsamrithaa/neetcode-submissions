class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        vowels = ['a', 'e', 'i', 'o', 'u']
        total = 0
        prefix = [0]
        ans = []
        for i, word in enumerate(words):
            if word[0] in vowels and word[-1] in vowels:
                    total += 1
            prefix.append(total)
        for query in queries:
            left, right = query[0], query[1]
            ans.append(prefix[right + 1] - prefix[left])
        return ans
