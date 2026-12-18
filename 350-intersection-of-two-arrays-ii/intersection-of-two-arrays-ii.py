class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        n = len(nums1)
        m = len(nums2)

        common = []

        frequency = {}

        for x in nums1:
            frequency[x] = frequency.get(x,0) + 1

        for x in nums2:
            if frequency.get(x,0) > 0:
                common.append(x)
                frequency[x]-=1

        return common
