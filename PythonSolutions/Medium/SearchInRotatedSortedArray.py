class Solution:
    def search(self, nums: list[int], target: int) -> int:
        n = len(nums)
        high = n-1 
        low = 0

        while low <= high: 
            mid = (low + high) // 2

            if nums[mid] == target: 
                return mid

            if nums[mid] < nums[low]:
                # We are in the right hand array 
                if nums[mid] < target <= nums[high]:
                    # We want to stay in the right hand array.
                    low = mid+1 
                else: 
                    high = mid-1

            elif nums[mid] >= nums[low]: 
                # We are in the left hand array
                if nums[low] <= target < nums[mid]: 
                    high = mid-1 
                else:
                    low = mid+1 
    
        return -1  