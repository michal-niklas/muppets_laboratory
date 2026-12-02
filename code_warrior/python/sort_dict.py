
import Test

def sort_dict(d):
	"""return a sorted list of tuples from the dictionary"""
	return sorted(d.items(), key=lambda a: a[1], reverse=True)


Test.assert_equals(sort_dict({3:1,2:2,1:3}), [(1,3),(2,2),(3,1)])
Test.assert_equals(sort_dict({1:2,2:4,3:6}), [(3,6),(2,4),(1,2)])
