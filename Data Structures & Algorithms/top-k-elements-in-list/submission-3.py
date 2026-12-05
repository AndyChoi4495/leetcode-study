class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        chk = {} 
        freq = [ [] for i in range(len(nums) + 1)]
        res = []
        for n in nums:
            chk[n] = 1 + chk.get(n, 0)
        for i , val in chk.items():
            freq[val].append(i)
        for i in range(len(freq) - 1, 0 , -1):
            
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res

        