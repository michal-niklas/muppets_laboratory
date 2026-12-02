Your query is not clear for me. You mix SQL data structures and Python data structures and it is not clear if this will be called from Python or from SQL. Your query should contain some code you are trying to execute.

With such a simple data in your SQL tables you can think of SQL tables as of Python dictionaries. `NUMSTR` dict represents you first SQL table, and I change `X` list of touples into dict:

	NUMSTR = {1: 'one', 2: 'two', 3: 'three'}
	X = {'three': 'odd', 'one': 'odd', 'two': 'even'}

	def show_even_odd(in_numbers):
		numbers_info = []
		for i in in_numbers:
			try:
				num_name = NUMSTR[i]
				eo = X[num_name]
			except KeyError:
				eo = '???'
			numbers_info.append(eo)
		print(' | '.join(['%4s' % x for x in numbers_info]))
		print(' | '.join(['%4s' % x for x in in_numbers]))


	def test():
		show_even_odd([1, 2, 3])


I stored data in `numbers_info` to display it in one line. It would be easier to show info about each number in separate line.
