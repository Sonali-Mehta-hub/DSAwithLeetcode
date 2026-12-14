class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        n = len(nums)
        dict = {}

        for i in range(n):
            if nums[i] in dict:
                return True
            else:
                dict[nums[i]] = 1
        return False