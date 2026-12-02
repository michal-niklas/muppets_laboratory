#include <vector>

using namespace std;

class SqInRect
{
  public:
  static std::vector<int> sqInRect(int lng, int wdth)
  {
		vector<int> result {};
		if (lng == wdth)
			return result;
		while (true)
			{
			if (lng == wdth)
				{
				result.push_back(lng);
				break;
				}
			if (lng < wdth)
				{
				result.push_back(lng);
				wdth -= lng;
				}
			if (wdth < lng)
				{
				result.push_back(wdth);
				lng -= wdth;
				}
			if (wdth == 1)
				{
				for (int i = 0; i < lng; ++i)
					result.push_back(1);
				break;
				}
			if (lng == 1)
				{
				for (int i = 0; i < wdth; ++i)
					result.push_back(1);
				break;
				}
			}
		return result;
  }
};
