class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        have0 = 0
        
        if nums[0] != 0:
            total=nums[0]
        else:
            total=1
            have0 += 1

        for i in range(1,len(nums)):
            if nums[i] != 0:
                total *= nums[i]
            else:
                have0 += 1   
        out = []
        if have0 == 0:
            for i in range(len(nums)):
                out.append((total//nums[i]))
        elif have0 == 1:
            for i in range(len(nums)):
                if (nums[i] != 0):
                    out.append(0)
                elif (nums[i] == 0):
                    out.append(total)
        else:
            for i in range(len(nums)):
                out.append(0)
    
        return out
            
