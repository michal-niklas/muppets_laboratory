#include <iostream>

using namespace std;

namespace Triangle
{
	bool isTriangle(int a, int b, int c) {
		if (a<=0 || b<=0 || c<=0)
			return false;
		return ((long)a+b>c && (long)a+c>b && (long)b+c>a);
		}
};


	bool test_trojk(int a, int b, int c ,int expected)
	{
		int g = Triangle::isTriangle(a,b,c);
		if (g == expected)
		{
			cout << a<< " " << b<< " " << c<< " "<< " ok\n";
			return true;
		}
		cout << a<< " " << b<< " " << c<< " "<<  " ERROR\n";
		return false;;
	}




	int main()
	{
		test_trojk(1,1,1,true);
		test_trojk(-3,5,8,false);
		test_trojk(0,5,4,false);
		test_trojk(2147483647,2147483647,2147483647, true);
		return 0;
	}

