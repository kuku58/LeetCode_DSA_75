class Solution(object):
    def plusOne(self, digits):
        if digits[len(digits) - 1] != 9:
            new_digit = digits[len(digits) - 1] + 1
            digits[len(digits) - 1] = new_digit
            return digits

        for i in range(len(digits) - 1, -1, -1):
            sum = digits[i] + 1
            if sum <=9:
                digits[i] = sum
                break
            elif i == 0:
                digits[i] = 1
                digits.append(0)
            else:
                digits[i] = 0
        return digits
