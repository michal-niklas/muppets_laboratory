#include <iostream>
#include <sstream>
#include <cmath>

using namespace std;


int summation1(int num){
	int r = 0;
	for (int i = 0; i <= num; ++i)
		r += i;
	return r;
}

int summation2(int num){
	return (num + 1) * num / 2;
}


int summation(int num)
{
    int r=0;
    for(int i=0; i<=num;i++)
    {
        r+=i;
    }
    return r;
}


bool test_sum(int n, int expected)
{
	int r = summation(n);
    cout << "sum(" << n << ")\t";
    if (r == expected)
    {
        cout << "ok\n";
        return true;
    }
    cout << "ERROR r="<< r << "; expected="<< expected << "\n";
    return false;
}


int main()
{
	test_sum(1, 1);
	test_sum(2, 3);
	test_sum(8, 36);
}
