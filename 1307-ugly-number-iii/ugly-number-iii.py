class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        l=1
        r=2*(10**9)
        ans=0
        lcm1=math.lcm(a,b)
        lcm2=math.lcm(b,c)
        lcm3=math.lcm(c,a)
        lcm4=math.lcm(a,b,c)
        def NoUgly(mid):
            count=mid//a+mid//b+mid//c
            count-=mid//lcm1
            count-=mid//lcm2
            count-=mid//lcm3
            count+=mid//lcm4
            return count
        while(l<=r):
            mid=(l+r)//2
            if NoUgly(mid)>=n:
                ans=mid
                r=mid-1
            else:
                l=mid+1
        return ans
