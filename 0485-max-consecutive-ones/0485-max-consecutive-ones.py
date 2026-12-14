class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        count=0
        n=len(nums)
        res=[]

        for i in range(n):
            if nums[i]==1:
                count+=1
                if i==n-1 and nums[n-1]==1:
                    res.append(count)
            else:
                res.append(count)
                count=0
        
        x=max(res)
        return x