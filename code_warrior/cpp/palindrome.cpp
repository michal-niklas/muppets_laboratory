#include <algorithm>
#include <string>
#include <iostream>

using namespace std;

bool is_palindrome(string slowo)
{
	slowo.erase(remove(slowo.begin(), slowo.end(), ' '), slowo.end());
    int x = slowo.length();
    for (long unsigned int i = 0; i < slowo.length() / 2; ++i)
    {
     //  string slowo erase (size_t pos = 0, size_t len = 1);
        char a, b;
        a = tolower(slowo[i]);
        b = tolower(slowo[x-i-1]);
        if(a != b)
          return false;
    }
    return true;
}

void test(const string &s)
	{
		cout << s << " is palindrome: " << is_palindrome(s) << endl;
	}


int main()
{
	test("ala");
	test("ela");
	test("kajak");
	test("ala ala");
	return 0;
}
