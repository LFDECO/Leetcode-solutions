class Solution:
    def isHappy(self, n: int) -> bool:  
        seen=set()
        l1=list(str(n))
        sum1=0
        for i in l1:
            sum1+=int(i)**2
        seen.add(sum1)
        while True:
            if sum1==1:
                return True
                break
            else:
                temp2=sum1
                temp3=0
                while temp2>0:
                    temp=temp2
                    quo=temp%10
                    temp3+=quo**2
                    temp2//=10
                sum1=temp3
                if sum1 in seen:
                    return False
                    break
                else:
                    seen.add(sum1)

