#include <stdio.h>

#include <stdlib.h>
#include <string.h>

typedef unsigned long long int ull; 

ull atollu(char *numstr)
	{
	ull r = 0;
	int ls, i;
	if (numstr == NULL)
		return 0;
	ls = strlen(numstr);
	for (i = 0; i < ls; ++i)
		{
		r *= 10;
		r += numstr[i] - '0';
		}
	return r;
	}

ull *eval(ull n){
	ull *result = calloc(2, sizeof(ull));
	int i, c, d, ec=0, oc=0;
	char buff[128];
	char even[128];
	char odd[128];
	odd[0] = '0';
	even[0] = '0';
	sprintf(buff, "%llu", n);
	int sl = strlen(buff);
	for (i = 0; i < sl; ++i)
	{
		c = buff[i];
		d = c - '0';
		if (d % 2 == 0)
			even[ec++] = c;
		else
			odd[oc++] = c;
	}
	even[ec] = 0;
	odd[oc] = 0;
	result[0] = atollu(even);
	result[1] = atollu(odd);
	return result;
}


void test_even_and_odd(ull n)
	{
	ull *r = eval(n);
	printf("%llu %llu %llu\n", n, r[0], r[1]);
	}


int main()
	{
	test_even_and_odd(126453);
	test_even_and_odd(3012);
	test_even_and_odd(4628);
	return 0;
	}
