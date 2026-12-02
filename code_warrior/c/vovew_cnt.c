#include <stdio.h>


#include <stddef.h>
#include <string.h>


const char *vowels = "aeiou";

size_t get_count(const char *s)
{
	int r = 0;
	if (s == NULL)
		return r;
	char *c = (char *)s;
	while (*c)
		{
		if (strchr(vowels, *c) != NULL)
			++r;
		++c;
		}
	return r;
}

void test(const char *s)
	{
		int c = get_count(s);
		printf("%s %d", s, c);
	}


int main()
{
	test("aba");
	test("");
	return 0;
}
