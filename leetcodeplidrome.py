class Solution:
    def isPalindrome(self, x: int) -> bool:
        sum=0
        asig=x
        while (0<x):
            dg=x%10
            sum=sum*10+dg # update the sum value
            x=x//10
        return asig==sum # its compere the value





