import nose.tools as Test


def look_and_say(data='1', maxlen=5):
	result = []
	for _ in range(maxlen):
		new_data = ''
		last_ch = data[0]
		last_l = 0
		for c in data:
			if c == last_ch:
				last_l += 1
			else:
				new_data += str(last_l) + last_ch
				last_l = 1
				last_ch = c
		new_data += str(last_l) + last_ch
		result.append(new_data)
		data = new_data
	return result

#		print('%s: %s' % (_, new_data))


def test():
	expected = ['11', '21', '1211', '111221', '312211', '13112221', '1113213211', '31131211131221', '13211311123113112211', '11131221133112132113212221']
	result = look_and_say('1', 10)
	Test.assert_equals(result, expected)

	expected = ['111312', '31131112', '1321133112', '11131221232112', '31131122111213122112', '13211321223112111311222112', '1113122113121122132112311321322112', '311311222113111221221113122112132113121113222112']
	result = look_and_say('132', 8)
	Test.assert_equals(result, expected)


test()
