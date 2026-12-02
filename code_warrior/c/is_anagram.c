#include <stdio.h>
#include <string.h>
#include <ctype.h>
#include <stdlib.h>


int cmp_fun(const void *a, const void *b)
	{
	return *(const char *)a - *(const char *)b;
	}


int get_letters(const char *txt, int l, char *result)
	{
	int i;
	for (i = 0; i < l; ++i)
		result[i] = tolower(txt[i]);
	qsort(result, l, 1, cmp_fun);
	return l;
	}


int is_anagram(const char *test, const char *original)
	{
	int sl1 = strlen(test);
	int sl2 = strlen(original);
	char *l1 = calloc(sl1 + 1, 1);
	char *l2 = calloc(sl2 + 1, 1);
	get_letters(test, sl1, l1);
	get_letters(original, sl2, l2);
	int r = strcmp(l1, l2);
	free(l1);
	free(l2);
	return r == 0;
	}


void test(const char *test, const char *original)
{
	int r = is_anagram(test, original);
	printf("%s, %s: %d\n", test, original, r);
}


int main()
{
	test("foefet", "toffee");
	test("Buckethead", "DeathCubeK");
	test("ala", "kot");
	test("ala", "al");
	test("apple", "pale");
	return 0;
}
