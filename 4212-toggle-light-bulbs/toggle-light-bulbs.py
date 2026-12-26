class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        nums = []
        for bulb in bulbs:
            if bulbs.count(bulb)%2==0:
                continue
            else:
                nums.append(bulb)
        print(nums)
        nums = list(set(nums))
        return sorted(nums)
        