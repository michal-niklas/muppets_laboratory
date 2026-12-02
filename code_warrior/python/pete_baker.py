#!/usr/bin/env python3
# -*- coding: utf8 -*-

import Test as test

def cakes(recipe, available):
	try:
		cnt = []
		for ingredient, amount_requeired in recipe.items():
			amount_avialble = available[ingredient]
			cnt.append(int(amount_avialble / amount_requeired))
		return min(cnt)
	except KeyError:
		return 0


test.describe('Testing Pete, the Baker')
test.it('gives us the right number of cakes')

recipe = {"flour": 500, "sugar": 200, "eggs": 1}
available = {"flour": 1200, "sugar": 1200, "eggs": 5, "milk": 200}
test.assert_equals(cakes(recipe, available), 2, 'Wrong result for example #1')

recipe = {"apples": 3, "flour": 300, "sugar": 150, "milk": 100, "oil": 100}
available = {"sugar": 500, "flour": 2000, "milk": 2000}
test.assert_equals(cakes(recipe, available), 0, 'Wrong result for example #2')

