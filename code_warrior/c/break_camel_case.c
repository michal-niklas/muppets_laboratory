#include <stdio.h>
#include <string.h>
#include <ctype.h>
#include <stdlib.h>


char* solution(const char *camelCase) {
	char *r;
	int upper_cnt = 0;
	int i = 0, j = 0;
	int sl = strlen(camelCase);
	for (i = 0; i < sl; ++i)
		if (isupper(camelCase[i]))
			++upper_cnt;
	r = (char *)malloc(sl + upper_cnt);
	for (i = 0, j = 0; i < sl; ++i, ++j)
		{
		if (isupper(camelCase[i]))
			{
			r[j] = ' ';
			r[++j] = camelCase[i];
		}
		else
			r[j] = camelCase[i];
		}
	r[j] = '\0';
	return r;
}

void do_test(const char *camel, const char *expected)
{
	char *r = solution(camel);
	if (strcmp(r, expected) == 0)
		printf("[%s] -> [%s]\tok\n", camel, r);
	else
		printf("[%s] -> [%s]\tERROR!!! ERROR!!! expected: [%s]\n", camel, r, expected);
}


int main()
{
	do_test("camelCase", "camel Case");
	do_test("thisIsAVeryLongIdentifierName", "this Is A Very Long Identifier Name");
	do_test("unshift", "unshift");  
	do_test("", "");  
}
