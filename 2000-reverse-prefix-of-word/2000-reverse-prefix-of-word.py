class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        pos=word.find(ch)
        if pos==-1:
            return word
        seg1=word[0:pos+1]
        seg2=word[pos+1:]
        seg1=seg1[::-1]
        return seg1+seg2
        
