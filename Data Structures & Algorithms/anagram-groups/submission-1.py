class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        

        res = defaultdict(list)

        for s in strs:
            cnt = [0] * 26
            for c in s:
                cnt[ord(c) - ord('a')] += 1
            signature = tuple(cnt) # (0,1,1)    
            res[signature].append(s)
        return list(res.values())
