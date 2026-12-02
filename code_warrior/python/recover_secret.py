import Test as test


def check_letter(letter, triplets):
	for i in range(len(triplets)):
		s = ''.join(triplets[i])
		if s.find(letter) > 0:
			return 0
	return 1


def clean_letter(letter, triplets):
	for i in range(len(triplets)):
		for j in range(len(triplets[i])):
			if letter == triplets[i][j]:
				triplets[i][j] = ''



def recoverSecret(triplets):
	"""triplets is a list of triplets from the secrent string. Return the string."""
	result = []
	while 1:
		found = 0
		for i in range(len(triplets)):
			for j in range(len(triplets[i])):
				letter = triplets[i][j]
				if letter:
					if check_letter(letter, triplets):
						found = 1
						result.append(letter)
						clean_letter(letter, triplets)
						break
		if not found:
			break
	return ''.join(result)


secret = "whatisup"
triplets = [
  ['t','u','p'],
  ['w','h','i'],
  ['t','s','u'],
  ['a','t','s'],
  ['h','a','p'],
  ['t','i','s'],
  ['w','h','s']
]

test.assert_equals(recoverSecret(triplets), secret)
