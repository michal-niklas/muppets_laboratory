class WhoLikes {
	public static String whoLikesIt(String... names) {
		if (names == null || names.length < 1)
			return "no one likes this";
		switch (names.length) {
			case 1:
				return names[0] + " likes this";
			case 2:
				return names[0] + " and " + names[1] + " like this";
			case 3:
				return names[0] + ", " + names[1] + " and " + names[2] + " like this";
			default:
				return names[0] + ", " + names[1] + " and " + (names.length - 2) + " others like this";
		}
	}

	public static void test(String expected, String... names)
	{
		String r = whoLikesIt(names);
		if (r.equals(expected))
			System.out.println("ok");
		else
			System.out.println("ERROR: " + names + "=" + r + "   expected: " + expected);
	}

	public static void main(String args[]) {
		test("no one likes this", null);
		test("Peter likes this", "Peter");
		test("Jacob and Alex like this", "Jacob", "Alex");
		test("Max, John and Mark like this", "Max", "John", "Mark");
		test("Alex, Jacob and 2 others like this", "Alex", "Jacob", "Mark", "Max");
	}

}
