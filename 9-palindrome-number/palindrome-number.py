class Solution:
    def isPalindrome(self, x: int) -> bool:
        y = 0
        z = x
        while z != 0:
            d = abs(z) % 10
            q = abs(z) // 10
            if z < 0:
                d = -d
                q = -q
            y = y * 10 + d
            z = q
        if y == x and x >= 0:
            return True
        else:
            return False