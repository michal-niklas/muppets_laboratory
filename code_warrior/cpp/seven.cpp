#include <utility>

class DivSeven
{
public:
	static std::pair <long long, long long> seven(long long m)
		{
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
		return {n, steps};
		}
};
