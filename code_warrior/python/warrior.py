#!/usr/bin/env python
# -*- coding: utf8 -*-

import Test

Position = {'high': 'h', 'low': 'l'}


class Warrior():
	def __init__(self, name):
		#each warrior should be created with a name and 100 health points
		self.name = name
		self.health = 100
		#default guard is "", that is unguarded
		self.block = ""
		self.deceased = False
		self.zombie = False

	def __str__(self):
		return 'name: %s;   health: %d' % (self.name, self.health)

	def attack(self, enemy, position):
		#attacking high deals 10 damage, low 5
		#0 damage if the enemy blocks in the same position
		damage = 0
		if enemy.block != position:
			damage += 10 if position == Position['high'] else 5
		#and even more damage if the enemy is not blocking at all
		if enemy.block == "":
			damage += 5
		enemy.set_health(enemy.health - damage)

	def set_health(self, new_health):
		#health cannot have negative values
		if new_health < 0:
			new_health = 0
		self.health = new_health
		#if a warrior is set to 0 health he is dead
		if self.health == 0:
			#he would be a zombie only if he was already dead
			if self.deceased:
				self.zombie = True
			self.deceased = True

Test.describe("First attack")
ninja = Warrior('Hanzo Hattori')
samurai = Warrior('Ryōma Sakamoto')
print(ninja)
print(samurai)

samurai.block = 'l'
ninja.attack(samurai, 'h')
Test.it("Even the brave Ryōma Sakamoto was easily hit; in the full test we would better call the best japanese swordsman ever")
Test.assert_equals(samurai.health, 90, 'Expected samurai health to equal 90, instead got ' + str(samurai.health))
print(ninja)
print(samurai)
