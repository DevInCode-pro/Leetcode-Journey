class Solution:
    def repeatedStringMatch(self, a: str, b: str, x: int, y: int) -> bool:
        lena=len(a)
        lenb=len(b)
        totala=lena*x
        totalb=lenb*y
        if totalb>totala:
            return False
        slack=min(lena-1,totala-totalb)
        if y > lena+2:
            y=lena+2
            totalb=lenb*y
        maxn=math.ceil(totalb/lena)+1
        usage=min(x,maxn)
        return (b*y)in (a*usage)[:totalb+slack]
        
        
        