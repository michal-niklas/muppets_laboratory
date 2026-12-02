#include <iostream>

#include <string>
#include <cstring>

using namespace std;

const char *vowels = "aeiou";


int getCount(const string& inputStr)
	{
	int num_vowels = 0;
	for (unsigned int i = 0; i < inputStr.length(); ++i)
		if (strchr(vowels, inputStr[i]) != NULL)
			++num_vowels;
	return num_vowels;
	}


void test(const string& inputStr)
	{
	int c = getCount(inputStr);
	cout << inputStr << "=" << c << endl;
	}


int main()
{
	test("aba");
	test("");
	return 0;
}
