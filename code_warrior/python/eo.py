def get_number_db(number_name):
	result = number_name
	cursor.execute('SELECT numeric FROM my_table WHERE String = ?', number_name)
	for txt in cursor.fetchall():
		result = txt[0]
	return result

def get_number(number_name):
	NUMSTR = {1: 'one', 2: 'two', 3: 'three'}
	for k, v in NUMSTR.items():
		if v == number_name:
			return k
	return number_name


def test():
	X = [('three','odd'), ('one','odd'), ('two','even')]
	for nn, eo in X:
		print('%s - %s' % (get_number(nn), eo))

test()


"""

If your problem is to get first value of each tuple and display its numeric value then such code looks like:

	X = [('three','odd'), ('one','odd'), ('two','even')]
	for nn, eo in X:
		print('%s - %s' % (get_number(nn), eo))

Now you must define `get_number()` function. With global `cursor` this may work:

	def get_number_db(number_name):
		result = number_name
		cursor.execute('SELECT numeric FROM my_table WHERE String = ?', number_name)
		for txt in cursor.fetchall():
			result = txt[0]
		return result

PS In this code I used `?` in `SELECT` to make prepared statement. It should be replaced with `number_name` by ODBC driver. Such operation can be done by Python: `"SELECT ... WHERE String = '%s'" % (number_name)`, but prepared statements are much better. They prevent against SQL Injection and database can better cache query plan for such statements.


"""
