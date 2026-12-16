"""
给你一个整数数组 nums。
你被允许 最多 将数组中的一个元素替换为任何其他整数值。
返回在执行至多一次替换后，可以获得的 最长非递减子数组 的长度。
子数组 是数组中的一段连续的元素序列。
如果数组中的每个元素都大于或等于其前一个元素（如果存在），则称该数组为 非递减 的。
"""

from typing import List
from functools import cache


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        res = 0

        @cache
        def dfs(i, k):
            """
            i = index; k = 1 or 0;
            dfs(i,k) = max(dfs(i-1,k),dfs(i-1,k-1))+1
            """
            if i <= 0:
                return 1
            if k == 0:
                return dfs(i - 1, k) + 1 if nums[i] >= nums[i - 1] else dfs(i - 1, k)

            return (
                max(dfs(i - 1, k), dfs(i - 1, k - 1)) + 1
                if nums[i] >= nums[i - 1]
                else max(dfs(i - 1, k), dfs(i - 1, k - 1) + 1)
            )

        return dfs(n - 1, 1)


s = Solution()
print(s.longestSubarray([8, -8]))


from typing import List
from functools import cache


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        @cache
        def dfs(i, k):
            if i == 0:
                return 1

            # 状态0：不修改任何元素
            if k == 0:
                if nums[i] >= nums[i - 1]:
                    return dfs(i - 1, 0) + 1
                return 1

            # 状态2：直接修改当前元素
            if k == 2:
                return dfs(i - 1, 0) + 1

            # 状态1：当前元素不修改
            res = 2

            if nums[i] >= nums[i - 1]:
                res = max(res, dfs(i - 1, 1) + 1)

            # 前一个元素被修改
            if i >= 2 and nums[i] >= nums[i - 2]:
                res = max(res, dfs(i - 1, 2) + 1)

            return res

        return max((dfs(i, k) for i in range(n) for k in range(3)), default=0)
