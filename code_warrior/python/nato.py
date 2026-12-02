import Test as test

letters =  {
	"A": "Alpha",  "B": "Bravo",   "C": "Charlie",
	"D": "Delta",  "E": "Echo",    "F": "Foxtrot",
	"G": "Golf",   "H": "Hotel",   "I": "India",
	"J": "Juliett","K": "Kilo",    "L": "Lima",
	"M": "Mike",   "N": "November","O": "Oscar",
	"P": "Papa",   "Q": "Quebec",  "R": "Romeo",
	"S": "Sierra", "T": "Tango",   "U": "Uniform",
	"V": "Victor", "W": "Whiskey", "X": "X-ray",
	"Y": "Yankee", "Z": "Zulu"
	}


def nato(word):
	result = []
	for c in word.upper():
		try:
			result.append(letters[c])
		except KeyError:
			pass
	return ' '.join(result)


test.assert_equals(nato("babble"), "Bravo Alpha Bravo Bravo Lima Echo")    
