#include <iostream>
#include <sstream>

#include <vector>
#include <map>

using namespace std;


class StockList {
public:
	static std::string stockSummary(std::vector<std::string> &lstOfArt, std::vector<std::string> &categories) {
		string result = "";
		if (categories.size() == 0 || lstOfArt.size() == 0)
			return result;
		std::map<std::string, int> code_counts;
		for (long unsigned int i = 0; i < categories.size(); ++i)
			if (categories[i].length() == 1)
				code_counts[categories[i]] = 0;

		for (long unsigned int j = 0; j < lstOfArt.size(); ++j) {
			string item = lstOfArt[j]; 
			size_t pos = item.find(' ');
			if (pos != string::npos) {
				string codes = item.substr(0, pos);
				int item_cnt = stoi(item.substr(pos + 1));
				for (long unsigned int i = 0; i < categories.size(); ++i)
					if (categories[i].length() == 1)
						if (codes.find(categories[i]) == 0)
							code_counts[categories[i]] += item_cnt;
			}
		}

		for (long unsigned int i = 0; i < categories.size(); ++i) {
			if (categories[i].length() != 1)
				continue;
			if (result.length() > 0)
				result += " - ";
			result += "(" + categories[i] + " : " + to_string(code_counts[categories[i]]) + ")";
		}
		return result;
	}
};


bool dotest(std::vector<std::string> &lstOfArt, std::vector<std::string> &categories, std::string expected)
{
	string r = StockList::stockSummary(lstOfArt, categories);
	//cout << "stockSummary(" << categories << ")\t";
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
	std::vector<std::string> art = {"ABAR 200", "CDXE 500", "BKWR 250", "BTSQ 890", "DRTY 600"};
	std::vector<std::string> cd = {"A", "B"};
	dotest(art, cd, "(A : 200) - (B : 1140)");
	art = {"BBAR 150", "CDXE 515", "BKWR 250", "BTSQ 890", "DRTY 600"};
	cd = {"A", "B", "C", "D"};
	dotest(art, cd, "(A : 0) - (B : 1290) - (C : 515) - (D : 600)");
	return 0;
}
