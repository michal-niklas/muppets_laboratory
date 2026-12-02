#include <iostream>

using namespace std;


bool isDivisible(int n, int x, int y) {
	if (n % x == 0 && n % y == 0)
		return true;
	return false;
}


bool testIsDivisible(int n, int x, int y, bool expected)
{
	bool r = isDivisible(n, x, y);
	if (r == expected) {
		cout << "testIsDivisible(" << n << ", " << x << ", " << y << ") ok\n";
		return true;
	}
	cout << "testIsDivisible(" << n << ", " << x << ", " << y << ") ERROR r="<< r << "; expected="<< expected << "\n";
	return false;
}


int main()
{
	testIsDivisible(3, 3, 4, false);
	testIsDivisible(12, 3, 4, true);
	testIsDivisible(8, 3, 4, false);
	testIsDivisible(48, 3, 4, true);
	testIsDivisible(100, 5, 10, true);
	testIsDivisible(100, 5, 3, false);
	testIsDivisible(4, 4, 2, true);
	testIsDivisible(5, 2, 3, false);
	testIsDivisible(17, 17, 17, true);
	testIsDivisible(17, 1, 17, true);
}
