"""
房间中有 n 只已经打开的灯泡，编号从 1 到 n 。墙上挂着 4 个开关 。

这 4 个开关各自都具有不同的功能，其中：

开关 1 ：反转当前所有灯的状态（即开变为关，关变为开）
开关 2 ：反转编号为偶数的灯的状态（即 2, 4, ...）
开关 3 ：反转编号为奇数的灯的状态（即 1, 3, ...）
开关 4 ：反转编号为 j = 3k + 1 的灯的状态，其中 k = 0, 1, 2, ...（即 1, 4, 7, 10, ...）
你必须 恰好 按压开关 presses 次。每次按压，你都需要从 4 个开关中选出一个来执行按压操作。

给你两个整数 n 和 presses ，执行完所有按压之后，返回 不同可能状态 的数量。
"""


class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        n = min(6, n)

        choices = [range(n), range(1, n, 2), range(0, n, 2), range(0, n, 3)]
        s = set()

        op = (True, False)
        for a in op:
            for b in op:
                for c in op:
                    for d in op:
                        choose = (a, b, c, d)
                        k = sum(choose)
                        if k > presses or (presses - k) % 2 != 0:
                            continue

                        lights = [True] * n
                        for pressed, changes in zip(choose, choices):
                            if pressed:
                                for c in changes:
                                    lights[c] = not lights[c]

                        s.add(tuple(lights))

        return len(s)
