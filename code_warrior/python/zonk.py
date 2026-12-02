import Test


def get_score(dice):
	score = 0
	if sorted(dice) == [1, 2, 3, 4, 5, 6]:
		return 1000

	dice_cnt = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0, 6: 0}
	three_values = {1: 1000, 2: 200, 3: 300, 4: 400, 5: 500, 6: 600}
	for x in dice:
		dice_cnt[x] += 1

	# 3 pairs
	pairs_cnt = 0
	for x, c in dice_cnt.items():
		if c == 2:
			pairs_cnt += 1
	if pairs_cnt == 3:
		return 750

	for x, c in dice_cnt.items():
		if c == 6:
			score += 4 * three_values[x]
	for x, c in dice_cnt.items():
		if c == 5:
			score += 3 * three_values[x]
	for x, c in dice_cnt.items():
		if c == 4:
			score += 2 * three_values[x]

	for x, c in dice_cnt.items():
		if c == 3:
			score += three_values[x]

	if dice_cnt[1] < 3:
		score += dice_cnt[1] * 100
	if dice_cnt[5] < 3:
		score += dice_cnt[5] * 50

	return score or "Zonk"


Test.describe("Example tests")
Test.assert_equals(get_score([1]), 100)
Test.assert_equals(get_score([2]), "Zonk")
Test.assert_equals(get_score([3]), "Zonk")
Test.assert_equals(get_score([4]), "Zonk")
Test.assert_equals(get_score([5]), 50)
Test.assert_equals(get_score([6]), "Zonk")
Test.assert_equals(get_score([1, 1]), 200)
Test.assert_equals(get_score([1, 1, 1]), 1000)
Test.assert_equals(get_score([1, 2, 3, 4, 5, 6]), 1000)
Test.assert_equals(get_score([2, 1, 3, 4, 5, 6]), 1000)
Test.assert_equals(get_score([2, 2, 3, 3, 6, 6]), 750)
Test.assert_equals(get_score([3, 2, 6, 4, 4, 6]), "Zonk")
