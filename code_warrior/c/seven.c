int *seven (long long m)
{
	static int result[2] = {42, 13};
	long long n = m;
	int r;
	long steps = 0;
	while (n >= 100)
		{
		++steps;
		r = n % 10;
		n = n / 10;
		n -= 2 * r;
		}
	result[0] = n;
	result[1] = steps;
	return result;
}

