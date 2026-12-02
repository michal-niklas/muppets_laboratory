public class vowel_cnt {

	public static int getCount(String str) {
		int vowelsCount = 0;
		for (int i = 0; i < str.length(); ++i)
			if ("aeiou".indexOf(str.charAt(i)) >= 0)
				++vowelsCount;
		return vowelsCount;
	}

}
