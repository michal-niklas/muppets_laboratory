#include <iostream>

#include <algorithm>
#include <string>

using namespace std;

string lower_sort_str(string& s)
{
	string r = "";
	for (unsigned int i = 0; i < s.length(); ++i)
		r += (char)tolower(s[i]);
	sort(r.begin(), r.end());
	return r;
}

bool is_anagram(std::string test, std::string original){
	string s1 = lower_sort_str(test);
	string s2 = lower_sort_str(original);
	return s1 == s2;
}

void test(std::string test, std::string original)
{
	bool r = is_anagram(test, original);
	cout << test << "," << original << r << endl;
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
