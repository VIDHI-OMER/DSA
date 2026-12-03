class Solution:
    def isPalindrome(self, x: int) -> bool:
        if(x<0):
            return False
        else:    
            s=0
            t=x
            while(t!=0):
                rem=t%10
                s= (s*10)+rem
                t//=10
            return(s==x)    

        


        