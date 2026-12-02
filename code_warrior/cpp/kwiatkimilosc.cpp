#include <iostream>

using namespace std;

bool lovefunc(int f1, int f2) {
	if((f1%2==0 && f2%2!=0) || (f2%2==0 && f1%2!=0))
		return true;
	return false;
}

bool test_lovefunc(int f1, int f2, bool expected) {
	bool r = lovefunc(f1, f2);
	if (r == expected) {
		cout << "lovefunc(" << f1 << ", " << f2 << ") ok\n";
		return true;
	}
	cout << "lovefunc(" << f1 << ", " << f2 << ") ERROR r="<< r << "; expected="<< expected << "\n";
	return false;
}


int main() {
	test_lovefunc(1, 2, true);
	test_lovefunc(0, 3, true);
	test_lovefunc(99, 198, true);

	test_lovefunc(0, 0, false);
	test_lovefunc(2, 2, false);
	test_lovefunc(101, 101, false);
	return 0;
}
