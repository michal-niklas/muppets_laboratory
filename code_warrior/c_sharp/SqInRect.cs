using System.Collections.Generic;

public class SqInRect {
	
	public static List<int> sqInRect(int lng, int wdth) {
		if (lng == wdth)
			return null;
		List<int> result = new List<int>();
		while (true)
			{
			if (lng == wdth)
				{
				result.Add(lng);
				break;
				}
			if (lng < wdth)
				{
				result.Add(lng);
				wdth -= lng;
				}
			if (wdth < lng)
				{
				result.Add(wdth);
				lng -= wdth;
				}
			if (wdth == 1)
				{
				for (int i = 0; i < lng; ++i)
					result.Add(1);
				break;
				}
			if (lng == 1)
				{
				for (int i = 0; i < wdth; ++i)
					result.Add(1);
				break;
				}
			}
		return result;
	}
}
