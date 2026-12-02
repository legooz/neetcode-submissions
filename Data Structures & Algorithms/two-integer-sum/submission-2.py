class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}

        index = 0

        for num in nums:
            diff = target - num
            if diff in hashmap:
                return [hashmap[diff], index]
            hashmap[num] = index
            index += 1
        

        return 0

