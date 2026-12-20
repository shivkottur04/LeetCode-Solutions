class Solution:
    def getLeastFrequentDigit(self, n: int) -> int:
        n = str(n)
        d = {}

        for i in n:
            if i not in d:
                d[i] = 1
            else:
                d[i] += 1

        min_val = min(d.values())
        min_digit = float('inf')

        for i in d:
            if d[i] == min_val:
                min_digit = min(min_digit, int(i))

        return min_digit