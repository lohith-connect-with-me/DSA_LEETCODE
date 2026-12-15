class Solution(object):
    def rotate(self, nums, k):
        n = len(nums)
        k = k % n

        res = []

        for i in range(n-k, n):
            res.append(nums[i])

        for j in range(n-k):
            res.append(nums[j])

        nums[:] = res
