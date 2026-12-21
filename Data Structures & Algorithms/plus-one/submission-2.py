class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        digits.reverse()
        for i in range(len(digits)):
            carry = False
            if digits[i] == 9:
                digits[i] = 0
                carry = True
            else:
                digits[i] += 1
                break
        if carry:
            digits.append(1)
        digits.reverse()
        return digits