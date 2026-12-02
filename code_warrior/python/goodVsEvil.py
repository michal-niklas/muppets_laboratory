import Test

"""
Hobbits - 1
Men - 2
Elves - 3
Dwarves - 3
Eagles - 4
Wizards - 10

Orcs - 1
Men - 2
Wargs - 2
Goblins - 2
Uruk Hai - 3
Trolls - 5
Wizards - 10
"""


def mlt_strngth(cnt_arr, strenght_arr):
	result = 0
	for i in range(len(cnt_arr)):
		try:
			result += cnt_arr[i] * strenght_arr[i]
		except:
			pass
	return result


def goodVsEvil(good, evil):
	goods_strength = [1, 2, 3, 3, 4, 10]
	evils_strength = [1, 2, 2, 2, 3, 5, 10]
	g_cnt = [int(s) for s in good.split(' ')]
	e_cnt = [int(s) for s in evil.split(' ')]
	gs = mlt_strngth(g_cnt, goods_strength)
	es = mlt_strngth(e_cnt, evils_strength)
	if gs > es:
		return 'Battle Result: Good triumphs over Evil'
	if es > gs:
		return 'Battle Result: Evil eradicates all trace of Good'
	return 'Battle Result: No victor on this battle field'


Test.expect(goodVsEvil('1 1 1 1 1 1', '1 1 1 1 1 1 1') == 'Battle Result: Evil eradicates all trace of Good', 'Evil should win')
Test.expect(goodVsEvil('0 0 0 0 0 10', '0 1 1 1 1 0 0') == 'Battle Result: Good triumphs over Evil', 'Good should win')
Test.expect(goodVsEvil('1 0 0 0 0 0', '1 0 0 0 0 0 0') == 'Battle Result: No victor on this battle field', 'Should be a tie')
