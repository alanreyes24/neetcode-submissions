class Solution:
    def findMin(self, nums: List[int]) -> int:

        l, r = 0, len(nums) - 1
        target = nums[0]

        while l <= r:

            if nums[l] < nums[r]:
                return min(nums[l], target)

            m = (l + r) // 2
            target = min(nums[m], target)

            if nums[m] >= nums[l]:
                l = m + 1
            else:
                r = m - 1
            
        return target

