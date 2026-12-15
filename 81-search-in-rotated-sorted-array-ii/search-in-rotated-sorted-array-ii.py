class Solution:
    def search(self, nums: list[int], target: int) -> bool:
        nums=list(set(nums))
        start=0
        stop=len(nums)-1
        while start<=stop:
            mid=(start+stop)//2
            if nums[mid]==target:
                return True
            if nums[start]<nums[mid]:
                if target>=nums[start] and target<nums[mid]:
                    stop=mid-1
                else:
                    start=mid+1
            else:
                if target>nums[mid] and target<=nums[stop]:
                    start=mid+1
                else:
                    stop=mid-1
        return False
                