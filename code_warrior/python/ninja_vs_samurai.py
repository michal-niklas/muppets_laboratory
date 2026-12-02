Position = {'high': 'h', 'low': 'l'}  # don't change this!


class Warrior():
	def __init__(self, name):
		# each warrior should be created with a name and 100 health points
		self.name = name
		self.health = 100
		# default guard is "", that is unguarded
		self.block = ""
		self.deceased = False
		self.zombie = False

	def attack(self, enemy, position):
		# attacking high deals 10 damage, low 5
		# 0 damage if the enemy blocks in the same position
		damage = 0
		if enemy.block != position:
			damage += 10 if position == Position['high'] else 5
		# and even more damage if the enemy is not blocking at all
		if enemy.block == "":
			damage += 5
		enemy.set_health(enemy.health - damage)

	def set_health(self, new_health):
		# health cannot have negative values
		self.health = max(0, new_health)
		# if a warrior is set to 0 health he is dead
		if self.health == 0:
			# he would be a zombie only if he was already dead
			if self.deceased:
				self.zombie = True
			else:
				self.deceased = True
				self.zombie = False


import codewars_test as test

ninja = Warrior('Hanzo Hattori')
samurai = Warrior('Ryoma Sakamoto')


@test.describe("First attack")
def first_attack():

	samurai.block = 'l'
	ninja.attack(samurai, 'h')

	@test.it("Even the brave Ryoma Sakamoto was easily hit; in the full test we would better call the best japanese swordsman ever")
	def check_up_health():
		test.assert_equals(samurai.health, 90, 'Expected samurai health to equal 90, instead got ' + str(samurai.health))
