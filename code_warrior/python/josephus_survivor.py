import Test

"""
josephus_survivor(7,3) => means 7 people in a circle;
one every 3 is eliminated until one remains
[1,2,3,4,5,6,7] - initial sequence
[1,2,4,5,6,7] => 3 (1, 3) is counted out
[1,2,4,5,7] => 6 (2, 6) is counted out
[1,4,5,7] => 2 (3, 9) is counted out
[1,4,5] => 7 (4, 12) is counted out
[1,4] => 5 (5, 15) is counted out
[4] => 1 (6, 18) counted out, 4 is the last element - the survivor!
"""


def josephus_survivor(n, k):
	q = range(1, n + 1)
	i = 0
	while q.count(0) < len(q) - 1:
		
		print('%s,   %d is out' % (q, q[counted]))
		q = q[:counted] + q[counted + 1:]
		counted = (counted + k) % len(q)
	return q[0] + 1


Test.assert_equals(josephus_survivor(7, 3), 4)
if 0:
	Test.assert_equals(josephus_survivor(11, 19), 10)
	Test.assert_equals(josephus_survivor(1, 300), 1)
	Test.assert_equals(josephus_survivor(14, 2), 13)
	Test.assert_equals(josephus_survivor(100, 1), 100)
