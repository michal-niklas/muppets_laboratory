public class UpsideDown {

	public static boolean areCharsUpsideTheSame(char ch1, char ch2)
		{
		if (ch1 == ch2 && "018".indexOf(ch1) >= 0)
			return true;
		if (ch1 == '6' && ch2 == '9')
			return true;
		if (ch1 == '9' && ch2 == '6')
			return true;
		return false;
		}

	public static boolean isUpsideNumberNumberTheSame(int n)
	{
		String sn = "" + n;
		int snl = sn.length();
		if (n < 10)
			return areCharsUpsideTheSame(sn.charAt(0), sn.charAt(0));
		for (int i = 0; i < snl / 2 + 1; ++i)
			{
			char ch1 = sn.charAt(i);
			char ch2 = sn.charAt(snl - i -1);
			if (! areCharsUpsideTheSame(ch1, ch2))
				return false;
			}
		return true;
	}

	public static int solve(int x, int y) {
		int result = 0;
		for (int i = x; i < y; ++i)
			if (isUpsideNumberNumberTheSame(i))
				{
				++result;
				}
		return result;
	}

	public static void test(int expected, int x, int y)
	{
		int r = solve(x, y);
		if (r == expected)
			System.out.println("ok");
		else
			System.out.println("ERROR: (" + x + ", " + y + ")=" + r + "   expected: " + expected);
	}

	 static void test_the_same()
	 {
		 for (int i = 0; i < 50; ++i)
			System.out.println("" + i + ": " + isUpsideNumberNumberTheSame(i));
		int[] test_cases = {6969, 9116, 96, 69, 66, 99};
		for (int i: test_cases)
			System.out.println("" + i + ": " + isUpsideNumberNumberTheSame(i));
	 }


	public static void main(String args[]) {
		test_the_same();
		
		test(3, 0,10);
		test(4, 10,100);
		test(12, 100,1000);
		test(20, 1000,10000);
		test(6, 10000,15000);
		test(9, 15000,20000);
		test(15, 60000,70000);
		test(55, 60000,130000);
	   }


	}
