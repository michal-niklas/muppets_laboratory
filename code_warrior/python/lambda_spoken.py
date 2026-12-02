import Test as test

spoken    = lambda greeting: '%s.' % (greeting)
shouted   = lambda greeting: '%s!' % (greeting.upper())
whispered = lambda greeting: '%s.' % (greeting.lower())

greet = lambda style, msg:   style(msg)

test.assert_equals(greet(spoken, "Hello"), "Hello.")
test.assert_equals(greet(shouted, "Hello"), "HELLO!")
test.assert_equals(greet(whispered, "Hello"), "hello.")
