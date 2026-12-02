import Test as test

import re
import string


TRANSLATION = (("too", "2"), ("to", "2"),
	("fore", "4"), ("for", "4"),
	("oo", "00"),
	("be", "b"), ("are", "r"), ("you", "u"), ("please", "pls"), ("people", "ppl"), ("really", "rly"), ("have", "haz"), ("know", "no"),
	("s", "z"),
)


def replace_ex(txt, f, t):
	ex = re.compile(f, re.IGNORECASE)
	return ex.sub(t, txt)


def upper_even_len_words(text):
	arr = text.split()
	r = []
	for i, s in enumerate(arr):
		if i % 2 != 0:
			s = s.upper()
		r.append(s)
	return ' '.join(r)


def char_count1(text):
	print('cnt: [%s]' % (text))
	r = 0
	after_exclamation = 0
	for c in text:
		if c == ' ':
			r += 1
		elif c in string.letters:
			r += 1
		elif c == '!':
			after_exclamation = 1
		elif c == '1':
				if not after_exclamation:
					r += 1
		elif c in string.digits:
			r += 1
	return r


def n00bify(txt):
	print(txt)
	lol_added = upperize = 0
	exclamation_new = ''
	r = txt
	if r[0] in 'hH':
		upperize = 1
	for c in ".,'":
		r = r.replace(c, '')
	for f, t in TRANSLATION:
		r = replace_ex(r, f, t)
	if r[0] in 'wW':
		r = 'LOL ' + r
		lol_added = 1
	if '?' in r:
		wrds_cnt = len(r.split())
		r = r.replace('?', '?' * wrds_cnt)
	if '!' in r:
		wrds_cnt = len(r.split())
		exclamation_new = ('!1' * wrds_cnt)[:wrds_cnt]
		r = r.replace('!', exclamation_new)
		add_exclamation = 1
	print(char_count1(r))
	if char_count1(r) >= 32:
		if lol_added:
			r = 'LOL OMG' + r[3:]
			if exclamation_new:
				exclamation_new2 = ('!1' * wrds_cnt)[:wrds_cnt + 1]
				r = r.replace(exclamation_new, exclamation_new2)
		else:
			r = 'OMG ' + r
	if upperize:
		r = r.upper()
	else:
		r = upper_even_len_words(r)
	return r


test.assert_equals(n00bify('Cake is very delicious'), 'Cake IZ very DELICIOUZ')
test.assert_equals(n00bify('Hi, how are you today?'), 'HI HOW R U 2DAY?????')
test.assert_equals(n00bify('I think it would be nice if we could all get along.'), 'OMG I think IT would B nice IF we COULD all GET along')
test.assert_equals(n00bify("Let's eat, Grandma!"), 'Letz EAT Grandma!1!')
test.assert_equals(n00bify("Woot woot woot woot woot woot!"), 'LOL OMG W00t W00T w00t W00T w00t W00T!1!1!1!1')
test.assert_equals(n00bify("Sometimes I use ? in the middle of a sentence; is that ok?!"), "OMG ZOMETIMEZ I UZE ?????????????? IN the MIDDLE of A zentence; IZ that OK??????????????!1!1!1!1!1!1!1")
test.assert_equals(n00bify("Oodles is a really fun word to say (in my opinion)."), 'OMG 00DLEZ iz A rly FUN word 2 zay (IN my OPINION)')
test.assert_equals(n00bify("Before you know it... wait, what does this have to do with UNO!?"), 'OMG B4 u NO it WAIT what DOEZ thiz HAZ 2 DO with UNO!1!1!1!1!1!1!1??????????????')
test.assert_equals(n00bify("After conversions, this should be!"), 'After CONVERZIONZ thiz ZHOULD b!1!1!')
test.assert_equals(n00bify("Never try cheating a Kata, friend."), "OMG NEVER try CHEATING a KATA friend")

#LOL W00T w00t W00T w00t W00T w00t!1!1!1!

"""
Oodles is a really fun word to say (in my opinion).
'OMG OODLEZ iz A rly FUN word 2 zay (IN my OPINION)' should equal
'OMG 00DLEZ iz A rly FUN word 2 zay (IN my OPINION)'

Before you know it... wait, what does this have to do with UNO!?
'OMG B4 u NO it WAIT what DOEZ thiz HAZ 2 DO with UNO!??????????????' should equal
'OMG B4 u NO it WAIT what DOEZ thiz HAZ 2 DO with UNO!1!1!1!1!1!1!1??????????????'


After conversions, this should be!
'OMG AFTER converzionz THIZ zhould B!1!1!1' should equal
'After CONVERZIONZ thiz ZHOULD b!1!1!'


Never try cheating a Kata, friend.
32
'Never TRY cheating A Kata FRIEND' should equal 'OMG NEVER try CHEATING a KATA friend'


"""
