class Solution:
    def countBits(self, n: int) -> list[int]:
        ans = [0]
        if n == 0:
            return ans
        r = 0
        # r位數
        while 2 ** r <= n:
            r+=1
            # 對於 0~(2^r-1) 1的數量最多為r, 2^r的數量為1 在來從2個開始
        
        # nlogn的寫法
        '''for i in range(1,r+1):
            # 往前查表去填後面的值 since 2**n+k的值已經在ans[k]中了
            for j in range((2**(i-1)), min(2**i, n + 1)):
                ans.append(ans[(j-(2**(i-1)))]+1)
                '''
        # n的寫法
        for i in range(1,n+1):
            m=ans[(i & (i - 1))]+1
            ans.append(m)
            
        return ans
