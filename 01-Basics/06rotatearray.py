n = len(nums)
k = 2
nums = [1,2,3,4]
k=k%n
# nums[:] = nums[n-k:] + nums[:n-k]
reverse(nums,n-k,n-1)
reverse(nums,0,n-k-1)
reverse(nums,0,n-1)

def reverse(nums,l,r):
    while l<r:
        nums[l],nums[r]=nums[r],nums[l]
        l+=1
        r-=1