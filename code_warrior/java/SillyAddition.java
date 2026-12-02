public class SillyAdditon {



	public static int add(int num1, int num2){
		String n1s = "" + num1;
		String n2s = "" + num2;
		while (n1s.length() < n2s.length())
			n1s = "0" + n1s;
		while (n2s.length() < n1s.length())
			n2s = "0" + n2s;
		String result = "";
		for (int i = 0; i < n1s.length(); ++i) {
				int a1 = n1s.charAt(i) - '0';
				int a2 = n2s.charAt(i) - '0';
				result += "" + (a1 + a2);
		}
		return Integer.parseInt(result);
	}


	public static void test(int n1, int n2, int expected)
	{
		int r = add(n1, n2);
		if (r == expected)
			System.out.println("ok");
		else
			System.out.println("ERROR: " + n1 + "+" + n2 + "=" + r + "   expected: " + expected);
	}

	public static void main(String args[]) {
		test(2, 11, 13);
		test(0, 0, 0);
		test(0, 1, 1);

		test(16, 18, 214);
		test(26, 39, 515);
		test(122, 81, 1103);
	}


}

