"""
给你一个整数数组 nums。
如果子数组中相邻元素的差值是一个常数，那么这个子数组被称为 等差子数组。
你可以将 nums 中的 最多 一个元素替换为任意一个 整数。然后，从 nums 中选择一个等差子数组。
返回一个整数，该整数表示你可以选择的 最长 等差子数组的长度。
子数组 是数组中一段连续的元素序列。
"""

from typing import List


class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return 2
        res = 0

        left = [1] * (n + 1)
        right = [1] * (n + 1)

        for i in range(1, n):
            if i >= 2 and nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2

        for i in range(n - 2, -1, -1):
            if i + 2 < n and nums[i + 2] - nums[i + 1] == nums[i + 1] - nums[i]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2
        res = max(left)

        for i in range(n):
            # 只连接左侧
            if i > 0:
                res = max(res, left[i - 1] + 1)

            # 只连接右侧
            if i < n - 1:
                res = max(res, right[i + 1] + 1)

            # 同时连接左右两侧
            if 0 < i < n - 1:
                diff = nums[i + 1] - nums[i - 1]
                # 公差必须是整数
                if diff % 2 != 0:
                    continue
                d = diff // 2
                l = r = 1
                # 判断左侧公差是否匹配
                if i >= 2 and nums[i - 1] - nums[i - 2] == d:
                    l = left[i - 1]

                # 判断右侧公差是否匹配
                if i + 2 < n and nums[i + 2] - nums[i + 1] == d:
                    r = right[i + 1]

                res = max(res, l + 1 + r)

        return res
