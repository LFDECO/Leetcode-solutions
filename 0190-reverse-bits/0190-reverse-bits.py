class Solution:
    def reverseBits(self, n: int) -> int:
        org=f"{n:032b}"
        org=org[::-1]
        
        return int(org,2)