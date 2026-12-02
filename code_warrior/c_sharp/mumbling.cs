using System;
using System.Globalization;

public class Accumul 
{

  public static String multiply_char(char c, int n) {
		string result = "" + Char.ToUpper(c, CultureInfo.CreateSpecificCulture("en-US"));
		for (int i = 0; i < n; ++i)
			result += c;
		return result;
	}

  
  public static string Accum(string s) 
  {
		string result = "";
    string sl = s.ToLower();
		for (int i = 0; i < s.Length; ++i)
			{
			if (i > 0)
				result += "-";
			result += multiply_char(sl[i], i);
			}
		return result;
  }
}
