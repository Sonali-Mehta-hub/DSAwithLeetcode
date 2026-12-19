
class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        nums.sort()
        n = len(nums)

        k = 3
        i = n - 1

        while i >= 0:
            if i == n - 1 or nums[i] != nums[i + 1]:
                k -= 1

                if k == 0:
                    return nums[i]

            i -= 1

        return nums[-1]
