import java.util.Arrays;

public class Kata {
	public static String sortStr(String s)
	{
		char t[] = s.toCharArray();
		Arrays.sort(t);
		return new String(t);
	}

  public static boolean isAnagram(String test, String original) {
	return sortStr(test.toLowerCase()).equals(sortStr(original.toLowerCase()));
  }


	public static void test(String s1, String s2)
	{
		boolean r = isAnagram(s1, s2);
		System.out.println(s1 + ", " + s2 + "=" + r);
	}

	public static void main(String args[]) {
		test("foefet", "toffee");
		test("Buckethead", "DeathCubeK");
		test("ala", "kot");
		test("ala", "al");
		test("apple", "pale");
}

}
