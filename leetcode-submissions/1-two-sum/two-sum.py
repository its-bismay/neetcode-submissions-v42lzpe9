class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        visited = {}
        for i, num in enumerate(nums):
            need = target - num
            if need in visited:
                return [i, visited[need]]
            visited[num] = i

        