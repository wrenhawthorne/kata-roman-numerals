import unittest

# number in
# output roman numeral
# 1 in > I out
# 10 in > X out

class RomanNumeralsTest(unittest.TestCase):
    # this is where the tests go
    def test_returns_I_when_given_1(self):
        self.assertEqual(convert_to_roman_numerals(1), 'I')
        # assert convert_to_roman_numerals(1) == 'I'
    def test_returns_II_when_given_2(self):
        self.assertEqual(convert_to_roman_numerals(2), 'II')

    def test_returns_III_when_given_3(self):
        self.assertEqual(convert_to_roman_numerals(3), 'III')

    def test_returns_IV_when_given_4(self):
        self.assertEqual(convert_to_roman_numerals(4), 'IV')
        

# this is where the function goes

def convert_to_roman_numerals(number):
    return 'I' * number


if __name__ == '__main__':
    unittest.main()