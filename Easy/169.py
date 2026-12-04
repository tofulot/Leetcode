class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        density = {}
        for i in nums:
            if i not in density.keys():
                density[i] =1
                continue
            density[i] += 1
        return max(density, key=density.get)