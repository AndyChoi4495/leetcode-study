class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        


        ''' 
        a - 0
        b - 1
        "act"
        a - 26 - 26 = 0
        b - 27 - 26 = 1
        '''
        res = defaultdict(list) 
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c) - ord('a')] += 1
            res[tuple(count)].append(s)
        return list(res.values())
