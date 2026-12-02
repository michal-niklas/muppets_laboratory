import Test as test

def calculate_age(year_of_birth, current_year):
	d = current_year - year_of_birth
	if d == 0:
		return "You were born this very year!"
	if d < 0:
		if d == -1:
			return "You will be born in 1 year."
		return "You will be born in %d years." % (-d)
	if d == 1:
		return "You are 1 year old."
	return "You are %d years old." % (d)


test.assert_equals(calculate_age(2012, 2016),"You are 4 years old.")
test.assert_equals(calculate_age(1989, 2016),"You are 27 years old.")
test.assert_equals(calculate_age(2000, 2090),"You are 90 years old.")
test.assert_equals(calculate_age(2000, 1990),"You will be born in 10 years.")
test.assert_equals(calculate_age(2000, 2000),"You were born this very year!")
test.assert_equals(calculate_age(900, 2900),"You are 2000 years old.")
test.assert_equals(calculate_age(2010, 1990),"You will be born in 20 years.")
test.assert_equals(calculate_age(2010, 1500),"You will be born in 510 years.")
test.assert_equals(calculate_age(2011, 2012),"You are 1 year old.")
test.assert_equals(calculate_age(2000, 1999),"You will be born in 1 year.")
