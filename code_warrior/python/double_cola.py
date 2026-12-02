import Test as test

def whoIsNext(names, r):
	start = 1
	grp = 1
	cnts = len(names)
	stop = start + cnts
	while stop <= r:
		grp += 1
		start += cnts
		cnts *= 2
		stop = start + cnts
	idx = (r - start) / (2 ** (grp - 1))
	return names[idx]


# start = 1, 6, 16, 36
#          5  10  20  40

# start = 1
# dbls = 1, cnts = 1 * 5
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 1), "Sheldon")
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 2), "Leonard")
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 3), "Penny")
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 4), "Rajesh")
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 5), "Howard")

# start = 6
# dbls = 2, cnts = 2 * 5
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 6), "Sheldon")
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 7), "Sheldon")
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 8), "Leonard")
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 9), "Leonard")
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 10), "Penny")
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 11), "Penny")
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 12), "Rajesh")
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 13), "Rajesh")
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 14), "Howard")
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 15), "Howard")

# start = 16
# dbls = 3
# idx = n - start / dbls
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 16), "Sheldon")
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 17), "Sheldon")
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 18), "Sheldon")
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 19), "Sheldon")
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 20), "Leonard")
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 21), "Leonard")
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 22), "Leonard")
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 23), "Leonard")
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 24), "Penny")
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 25), "Penny")
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 26), "Penny")
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 27), "Penny")
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 28), "Rajesh")
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 29), "Rajesh")
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 30), "Rajesh")
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 31), "Rajesh")
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 32), "Howard")
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 33), "Howard")
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 34), "Howard")
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 35), "Howard")

# start = 36
# dbls = 4
test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 36), "Sheldon")


test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 52), "Penny")

test.assert_equals(whoIsNext(["Sheldon", "Leonard", "Penny", "Rajesh", "Howard"], 7230702951), "Leonard")
