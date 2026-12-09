class Solution:
    def addBinary(self, a: str, b: str) -> str:
        dig_a=int(a,2)
        dig_b=int(b,2)
        sum1=dig_a+dig_b
        return format(sum1,'b')