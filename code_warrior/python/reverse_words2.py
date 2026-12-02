def reverse_words(s):
    return ' '.join(reversed(s.split()))

import codewars_test as test

@test.describe("Fixed Tests")
def fixed_tests():
    @test.it("Basic Tests")
    def basic_tests():
        test.assert_equals(reverse_words("hello world!"), "world! hello")
