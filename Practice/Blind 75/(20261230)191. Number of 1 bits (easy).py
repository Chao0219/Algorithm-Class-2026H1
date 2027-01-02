class Solution:
    def hammingWeight(self, n: int) -> int:
        '''
        # n(1)
        # Let k be the smallest integer such that 2^k > n
        k = 0
        while 2**k <= n:
            k += 1
        ## Use a variable to store count
        num = 0
        while k >= 0:
            if 2**(k-1) <= n:
                num += 1
                n -= 2**(k-1)
            k -= 1
        '''
        # n(O(popcount(n))
        num = 0
        while n > 0 :
            num += 1
            n =(n & (n-1)) 

        return num
