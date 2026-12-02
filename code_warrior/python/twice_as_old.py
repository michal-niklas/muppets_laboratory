import Test as test

# Сalculate how many years ago the father was twice as old as his son (or in how many years he will be twice as old).

def twice_as_old(dad_years_old, son_years_old):
	return abs(dad_years_old - 2 * son_years_old)

test.assert_equals(twice_as_old(36,7) , 22)
test.assert_equals(twice_as_old(55,30) , 5)
test.assert_equals(twice_as_old(42,21) , 0)
test.assert_equals(twice_as_old(22,1) , 20)
test.assert_equals(twice_as_old(29,0) , 29)

"""
36, 7, 22

36 + 22 = 58
7 + 22 = 29
29 * 2 = 58

wo + x = 2 * (ws + x)
wo + x = 2 * ws + 2x
wo = 2 * ws + x
wo - 2ws = x

36 * 2 * 7 = 36 - 14 =  22

"""
