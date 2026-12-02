public class CamelCase {

	static String toCamelCase(String s){
		String result = "";
		boolean last_special = false;
		for (int i = 0; i < s.length(); ++i) {
			char c = s.charAt(i);
			if (c == '-' || c == '_') {
				last_special = true;
				continue;
			}
			if (last_special) {
				result += Character.toUpperCase(c);
				last_special = false;
			}
			else {
				result += c;
			}
		}
		return result;
	}


	public static void test(String s, String expected)
	{
		String r = toCamelCase(s);
		if (r.equals(expected))
			System.out.println("ok");
		else
			System.out.println("ERROR: " + s + "=" + r + "   expected: " + expected);
	}

	public static void main(String args[]) {
		test("the-stealth-warrior", "theStealthWarrior");
		test("The_Stealth_Warrior", "TheStealthWarrior");
}


}

