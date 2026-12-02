#include <iostream>
#include <regex>

using namespace std;

bool rej_z_poznania(const string& text)
	{
	std::regex re("P[OZ] *[A-Z0-9]{5}");
	std::smatch m;
	return std::regex_match(text, m, re); 
	}


int main()
	{
	std::vector<std::string> lines = {"PO12345", "PO 12345", "PZ973ND", "WE20456"};
	for (string r: lines)
		cout << r << " jest z Poznania=" << rej_z_poznania(r) << endl;
	}
