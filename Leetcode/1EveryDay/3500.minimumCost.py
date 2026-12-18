"""
给你两个长度相等的整数数组 nums 和 cost，和一个整数 k。
你可以将 nums 分割成多个子数组。第 i 个子数组由元素 nums[l..r] 组成，其代价为：
(nums[0] + nums[1] + ... + nums[r] + k * i) * (cost[l] + cost[l + 1] + ... + cost[r])。
注意，i 表示子数组的顺序：第一个子数组为 1，第二个为 2，依此类推。
返回通过任何有效划分得到的 最小 总代价。
子数组 是一个连续的 非空 元素序列。
"""

import re
from functools import cache
from itertools import accumulate
from typing import List


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        m = len(cost)
        """
        (nums[0] + nums[1] + ... + nums[r] + k * i) * (cost[l] + cost[l + 1] + ... + cost[r])
        """
        s = list(accumulate(nums, initial=0))
        c = list(accumulate(cost, initial=0))

        # 那么最后一个子数组的代价就是
        # (s[i+1] + k*j) * (c[i+1] - c[p]) p 是最后一个子数组的起点
        @cache
        def dfs(i):
            if i < 0:
                return 0
            res = float("inf")
            for p in range(i + 1):
                res = min(
                    res, dfs(p - 1) + (k * (c[n] - c[p])) + s[i + 1] * (c[i + 1] - c[p])
                )

            return res

        return dfs(n - 1)

    def minimumCost1(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        m = len(cost)
        """
        (nums[0] + nums[1] + ... + nums[r] + k * i) * (cost[l] + cost[l + 1] + ... + cost[r])
        """
        s = list(accumulate(nums, initial=0))
        c = list(accumulate(cost, initial=0))

        # 那么最后一个子数组的代价就是
        # (s[i+1] + k*j) * (c[i+1] - c[p]) p 是最后一个子数组的起点
        @cache
        def dfs(i, j):
            """
            到i的时候，把它分成j段时候的最小代价。
            dfs(i,j) = min(dfs(p-1,j-1)) + (s[i+1] + k*j) * (c[i+1] - c[p]) for p in range(i+1)
            """
            if i < 0:
                return 0
            if j == 1:
                return (s[i + 1] + k * j) * (c[i + 1] - c[0])
            res = float("inf")
            for p in range(j - 1, i + 1):
                res = min(
                    res, (dfs(p - 1, j - 1)) + (s[i + 1] + k * j) * (c[i + 1] - c[p])
                )
            return res

        return min(dfs(n - 1, j) for j in range(1, n + 1))


# 优化：我们现在规定：每遇到一个子数组的起点，就对这个起点及其之后的所有元素收取一次 k * cost。
