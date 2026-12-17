"""
给你两个由小写英文字母组成的字符串 s 和 t。
你最多可以选择 s 中的一个下标，并将该下标处的字符 替换 为任意小写英文字母。
如果可以使 s 成为 t 的一个 子序列，则返回 true；否则返回 false。
子序列 是指通过删除另一个字符串中的某些字符或不删除任何字符，
并且不改变剩余字符相对顺序后得到的字符串。
"""

from functools import cache
from typing import List


class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        """
        dfs(i,j,k) 有k次机会的时候，i结尾的s是不是t以j结尾的子序列
        1.跳过t[j]
        2.i == j 那么 i-1，j-1
        3.i != j 那么 修改之后 i-1，j-1 ，k-1或者直接不改，重来
        """

        @cache
        def dfs(i, j, k) -> bool:
            if i < 0:
                return True

            if j < 0:
                return False

            if s[i] == t[j]:
                return dfs(i - 1, j - 1, k)

            return dfs(i, j - 1, k) or (k > 0 and dfs(i - 1, j - 1, k - 1))

        n = len(s)
        m = len(t)

        return dfs(n - 1, m - 1, 1)
