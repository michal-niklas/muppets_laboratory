#include <stdio.h>
#include <string.h>
#include <ctype.h>
#include <stdlib.h>


char *accum(const char *source)
{
	int sl = strlen(source);
	int max_len = sl * sl / 2 + sl + 10;
	int i = 0;
	int j = 0;
	int k = 0;
	char lc;
	char *result = calloc(max_len, 1);
	for (i = 0; i < sl; ++i)
		{
		if (i > 0)
			result[j++] = '-';
		result[j++] = toupper(source[i]);
		lc = tolower(source[i]);
		for (k = 0; k < i; ++k)
			result[j++] = lc;
		}
	return result;
}


void test_accum(const char *str, const char *expected)
{
	char *r = accum(str);
    printf("accum(%s)\t", str);
    if (strcmp(r, expected) == 0)
    {
        printf("ok\n");
        return;
    }
    printf("ERROR r=\n%s\nexpected=\n%s\n", r, expected);
}

int main()
	{
	test_accum("ZpglnRxqenU", "Z-Pp-Ggg-Llll-Nnnnn-Rrrrrr-Xxxxxxx-Qqqqqqqq-Eeeeeeeee-Nnnnnnnnnn-Uuuuuuuuuuu");
	test_accum("NyffsGeyylB", "N-Yy-Fff-Ffff-Sssss-Gggggg-Eeeeeee-Yyyyyyyy-Yyyyyyyyy-Llllllllll-Bbbbbbbbbbb");
	}
