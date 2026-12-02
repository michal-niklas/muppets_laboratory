#include <string.h>
#include <stdio.h>
#include <ctype.h>


bool is_palindrome(const char *str_in) {
	int sl = strlen(str_in);
	int m = sl / 2;
	int i;
	for (i = 0; i < m; ++i)
	{
		int ch1 = tolower(str_in[i]);
		int ch2 = tolower(str_in[sl - i - 1]);
		if (ch1 != ch2)
			return false;
	}
	return true;
}


const char *true_false(bool b)
{
	if (b)
		return "true";
	return "false";
}

void test(const char *str_in)
	{
		printf("%s=%s\n", str_in, true_false(is_palindrome(str_in)));
	}


int main()
{
	test("a");
	test("ab");
	test("abc");
	test("aba");
	test("abA");
	return 0;
}
