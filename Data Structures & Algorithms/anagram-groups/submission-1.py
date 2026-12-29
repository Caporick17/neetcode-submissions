class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        d = {}

        for i in strs:
            k  = "".join(sorted(i))
            d.setdefault(k,[]).append(i)

        return list(d.values())
        
            