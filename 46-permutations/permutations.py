class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        res = []
        curr = []
        n = len(nums)
        freq = [False] * n

        def backtrack(idx):
            if idx == n:
                res.append(curr[:])
                return

            for i in range(n):
                if not freq[i]:
                    freq[i] = True
                    curr.append(nums[i])

                    backtrack(idx + 1)

                    curr.pop()
                    freq[i] = False

        backtrack(0)
        return res