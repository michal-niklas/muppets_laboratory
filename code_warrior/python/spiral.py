import Test

RIGHT = 0
DOWN = 1
LEFT = 2
UP = 3

DIRECTIONS = {RIGHT: 'right', DOWN: 'down', LEFT: 'left', UP: 'up'}

WALL = {0: '.', 1: '#'}


class Spiral():
	def __init__(self, size):
		self.size = size
		self.changes = 0
		self.spiral = []
		self.direction = RIGHT
		self.y = size - 1
		self.x = 0

	def make_spiral(self):
		empty_row = [0 for _ in range(self.size)]
		for _ in range(self.size):
			self.spiral.append(empty_row[:])
		#('dir: %s ' % (DIRECTIONS[self.direction]))
		self.set_point()
		while 1:
			self.move_forward()

			if self.x < 0:
				self.change_direction()
				self.x = 0
			elif self.x >= self.size:
				self.change_direction()
				self.x = self.size - 1
			elif self.y < 0:
				self.change_direction()
				self.y = 0
			elif self.y >= self.size:
				self.change_direction()
				self.y = self.size - 1
			elif self.get_point() == 1:
				self.change_direction()
			elif not self.next_valid(self.x, self.y):
				self.move_back()
				self.change_direction()
			else:
				self.set_point()

			if self.changes >= self.size:
				break
		result = self.spiral[:]
		result.reverse()
		return result

	def print_spiral(self):
		for i in range(len(self.spiral) - 1, -1, -1):
			row = ''.join([WALL[x] for x in self.spiral[i]])
			print('%s:  %s' % (i + 1, row))

	def set_point(self):
		if self.spiral[self.y][self.x] == 0:
			self.spiral[self.y][self.x] = 1
			#print('\n')
			#self.print_spiral()

	def get_point(self):
		try:
			return self.spiral[self.y][self.x]
		except:
			return 2

	def next_valid(self, x, y):
		if self.direction == RIGHT:
			x += 1
		elif self.direction == LEFT:
			x -= 1
		elif self.direction == DOWN:
			y -= 1
		elif self.direction == UP:
			y += 1
		if x < 0 or x >= len(self.spiral) or y < 0 or y >= len(self.spiral):
			return 2
		if self.spiral[y][x] == 0:
			return 1
		return 0

	def move_forward(self):
		if self.direction == RIGHT:
			self.x += 1
		elif self.direction == LEFT:
			self.x -= 1
		elif self.direction == DOWN:
			self.y -= 1
		elif self.direction == UP:
			self.y += 1

	def move_back(self):
		if self.direction == RIGHT:
			self.x -= 1
		elif self.direction == LEFT:
			self.x += 1
		elif self.direction == DOWN:
			self.y += 1
		elif self.direction == UP:
			self.y -= 1

	def change_direction(self):
		self.changes += 1
		self.direction += 1
		self.direction = self.direction % 4
		#print('\t\t%d change dir to %s ' % (self.changes, DIRECTIONS[self.direction]))


def spiralize(size):
	# Make a snake
	if size < 1:
		return []
	spiral = Spiral(size)
	return spiral.make_spiral()


if 1:
	Test.assert_equals(spiralize(1), [[1]])

if 1:
	Test.assert_equals(spiralize(2), [
							[1,1],     # 3
							[0,1]])    # 1

if 1:
	Test.assert_equals(spiralize(3), [
							[1,1,1],   # 7
							[0,0,1],   # 1
							[1,1,1]])  # 7

if 1:
	Test.assert_equals(spiralize(4), [
							[1,1,1,1],   # 15
							[0,0,0,1],   # 1
							[1,0,0,1],   # 9
							[1,1,1,1]])  # 15


if 1:
	Test.assert_equals(spiralize(5), [
							[1,1,1,1,1],  # 31
							[0,0,0,0,1],  # 1
							[1,1,1,0,1],  # 29
							[1,0,0,0,1],  # 17
							[1,1,1,1,1]]) # 31 

if 1:
	Test.assert_equals(spiralize(8), [
							[1,1,1,1,1,1,1,1],   # 255
							[0,0,0,0,0,0,0,1],   #   1
							[1,1,1,1,1,1,0,1],   # 253
							[1,0,0,0,0,1,0,1],   # 133
							[1,0,1,0,0,1,0,1],   # 165
							[1,0,1,1,1,1,0,1],   # 189
							[1,0,0,0,0,0,0,1],   # 129
							[1,1,1,1,1,1,1,1]])  # 255
