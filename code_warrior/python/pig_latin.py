import Test
"""
You should 'pig' "uisQay ustodietcay psosiay ustodescay ?":
'uisQay ustodietcay psosiay ustodescay ?ay' should equal 'uisQay ustodietcay psosiay ustodescay ?'

You should 'pig' "Oay emporatay oay oresmay !": 'Oay emporatay oay oresmay ' should equal 'Oay emporatay oay oresmay !'

"""




import re

RE_WORD = re.compile(r'^([a-zA-Z]+)(.*)$')


def pig_latin_word(s):
	word = ''
	postfix = s
	rx = RE_WORD.search(s)
	if rx:
		word = rx.group(1)
		postfix = rx.group(2)
	if word:
		return word[1:] + word[0] + 'ay' + postfix
	return postfix


def pig_it(text):
	return ' '.join([pig_latin_word(s) for s in text.split(' ')])


Test.assert_equals(pig_it('Pig latin is cool'), 'igPay atinlay siay oolcay')
Test.assert_equals(pig_it('This is my string'), 'hisTay siay ymay tringsay')
Test.assert_equals(pig_it('Quis custodiet ipsos custodes ?'), 'uisQay ustodietcay psosiay ustodescay ?')
Test.assert_equals(pig_it('O tempora o mores !'), 'Oay emporatay oay oresmay !')

"""
uisQay ustodietcay psosiay ustodescay ?

Quis custodiet ipsos custodes ?
"""
