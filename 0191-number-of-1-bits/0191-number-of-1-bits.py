class Solution:
    def hammingWeight(self, n: int) -> int:
        org=format(n,'b')
        return org.count("1")