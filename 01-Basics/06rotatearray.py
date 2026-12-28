nums = [1,2,3,4]
n = len(nums)
k = 2
k=k%n
def reverse(nums,l,r):
    while l<r:
        nums[l],nums[r]=nums[r],nums[l]
        l+=1
        r-=1
# nums[:] = nums[n-k:] + nums[:n-k]
reverse(nums,n-k,n-1)
reverse(nums,0,n-k-1)
reverse(nums,0,n-1)

print(nums)

