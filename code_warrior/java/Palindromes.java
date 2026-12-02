public class Palindromes {
	public static boolean isPalindrome(String s)
	{
		int sl = s.length();
		if (sl > 1)
			for (int i = 0; i < sl / 2; ++i)
				if (s.charAt(i) != s.charAt(sl - i - 1))
					return false;
		return true;
	}


	public static boolean isNumPalindrome(long n)
	{
		return isPalindrome(Long.toString(n));
	}


	public static long reverseNum(long n)
	{
		StringBuilder tmp = new StringBuilder(Long.toString(n));
		tmp.reverse();
		return Long.parseLong(tmp.toString());
	}


    public static int palindromeChainLength(long n)
    {
		int r = 0;
		while (true)
		{
			if (isNumPalindrome(n))
				return r;
			++r;
			n += reverseNum(n);
		}
	}


	public static void test_palindrome_chain_length(long n, int expected)
	{
		int r = palindromeChainLength(n);
		if (r == expected)
			System.out.println(n + ": ok");
		else
			System.out.println(n + ": error!!!  r=" + r + "   expected=" + expected);
	}


    public static void main(String[] args)
    {
		test_palindrome_chain_length(1,  0);
		test_palindrome_chain_length(88, 0);
		test_palindrome_chain_length(87, 4);
		test_palindrome_chain_length(89, 24);
		test_palindrome_chain_length(10, 1);
	}
}

