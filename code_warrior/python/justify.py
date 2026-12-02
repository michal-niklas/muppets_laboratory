import re

import Test as test


LOREM_JUSTIFIED_30 = """Lorem  ipsum  dolor  sit amet,
consectetur  adipiscing  elit.
Vestibulum    sagittis   dolor
mauris,  at  elementum  ligula
tempor  eget.  In quis rhoncus
nunc,  at  aliquet orci. Fusce
at   dolor   sit   amet  felis
suscipit   tristique.   Nam  a
imperdiet   tellus.  Nulla  eu
vestibulum    urna.    Vivamus
tincidunt  suscipit  enim, nec
ultrices   nisi  volutpat  ac.
Maecenas   sit   amet  lacinia
arcu,  non dictum justo. Donec
sed  quam  vel  risus faucibus
euismod.  Suspendisse  rhoncus
rhoncus  felis  at  fermentum.
Donec lorem magna, ultricies a
nunc    sit    amet,   blandit
fringilla  nunc. In vestibulum
velit    ac    felis   rhoncus
pellentesque. Mauris at tellus
enim.  Aliquam eleifend tempus
dapibus. Pellentesque commodo,
nisi    sit   amet   hendrerit
fringilla,   ante  odio  porta
lacus,   ut   elementum  justo
nulla et dolor."""


LOREM_NORMAL = re.sub(r'\s+', ' ', LOREM_JUSTIFIED_30)
print(LOREM_NORMAL)

LOREM_JUSTIFIED_15 = LOREM_NORMAL


class Justifier(object):
	def __init__(self, text, line_width):
		self.text = text
		self.line_width = line_width
		self.lines = []
		self.curr_line = ''

	def justify_line(self):
		line = self.curr_line
		diff_spaces = self.line_width - len(line)
		if diff_spaces > 0:
			words = self.curr_line.split(' ')
			if len(words) > 1:
				filler = ' '
				spaces = list(' ' * (len(words) - 1))
				idx = 0
				while diff_spaces > 0:
					if idx >= len(spaces):
						idx = 0
					spaces[idx] += filler
					idx += 1
					diff_spaces -= 1
				line_arr = []
				for i in range(len(spaces)):
					line_arr.append(words[i])
					line_arr.append(spaces[i])
				line_arr.append(words[-1])
				line = ''.join(line_arr)
		self.lines.append(line)
		self.curr_line = ''

	def justify_last_line(self):
		if self.curr_line:
			self.lines.append(self.curr_line)

	def add_word(self, word):
		if self.curr_line:
			curr_line2 = self.curr_line + ' ' + word
		else:
			curr_line2 = word
		if len(curr_line2) <= self.line_width:
			self.curr_line = curr_line2
		else:
			self.justify_line()
			self.curr_line = word

	def justify(self):
		for word in self.text.split(' '):
			self.add_word(word)
		self.justify_last_line()
		return '\n'.join(self.lines)


def justify(text, width):
	print('text: [%s]' % (repr(text)))
	print('width: %d' % (width))
	justifier = Justifier(text, width)
	return justifier.justify()


#test.assert_equals(justify('123 45 6', 7), '123  45\n6')
test.assert_equals(justify(LOREM_NORMAL, 15), LOREM_JUSTIFIED_15)
test.assert_equals(justify(LOREM_NORMAL, 30), LOREM_JUSTIFIED_30)
