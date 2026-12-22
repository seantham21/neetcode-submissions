class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        length = len(nums)
        res = set()

        for i in range(length):
            target = -nums[i]
            seen = set()

            for j in range(i + 1, length):
                complement = target - nums[j]

                if complement in seen:
                    triplet = tuple(sorted([nums[i], nums[j], complement]))
                    res.add(triplet)

                seen.add(nums[j])

        return [list(triplet) for triplet in res]