class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        total_sum = 0
        global_max = max(nums)
        global_min = min(nums)
        curr_max = 0
        curr_min = 0
        if global_max < 0:
            return global_max
        for x in nums:
            total_sum += x
            if curr_max < 0:
                curr_max = x
            else:
                curr_max += x
            global_max = max(curr_max, global_max)
            if curr_min > 0:
                curr_min = x
            else:
                curr_min += x
            global_min = min(curr_min, global_min)
        cand_b = total_sum - global_min
        return max(global_max, cand_b)
