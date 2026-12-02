spoken    = lambda greeting: greeting + '.'
shouted   = lambda greeting: greeting.upper() + '!'
whispered = lambda greeting: greeting.lower() + '.'

greet = lambda style, msg: style(msg)

import codewars_test as test

@test.describe('Lambdas as a mechanism for Open/Closed')
def desc():
    @test.it('Sample test cases')
    def it():
        test.assert_equals(greet(spoken, "Hello"), "Hello.")
        test.assert_equals(greet(shouted, "Hello"), "HELLO!")
        test.assert_equals(greet(whispered, "Hello"), "hello.")