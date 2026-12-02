import java.util.*; 
import static org.junit.Assert.*;
import org.junit.Test;



public class PlayPass {
	static String UPPER_LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";
	static String LOWER_LETTERS = "abcdefghijklmnopqrstuvwxyz";
	static String DIGITS = "0123456789";
	
	public static char shift_letter(char c, int n) {
		int idx = UPPER_LETTERS.indexOf(c);
		if (idx >= 0)
			return UPPER_LETTERS.charAt((idx + n) % UPPER_LETTERS.length());
		idx = LOWER_LETTERS.indexOf(c);
		if (idx >= 0)
			return LOWER_LETTERS.charAt((idx + n) % LOWER_LETTERS.length());
		return c;
	}

	public static String pass_step1(String s, int n) {
		// shift each letter by a given number but the transformed letter must be a letter (circular shift)
		String r = "";
		for (char c: s.toCharArray())
			r += shift_letter(c, n);
		return r;
		}

	public static String pass_step2(String s) {
		// replace each digit by its complement to 9
		String r = "";
		for (char c: s.toCharArray())
			if (DIGITS.indexOf(c) >= 0)
				r += ('9' - c);
			else
				r += c;
		return r;
		}

		
	public static String pass_step3(String s) {
		return s;
	}

	
	public static String pass_step4(String s) {
		String r = "";
		char c;
		for (int i = 0; i < s.length(); ++i) {
			c = s.charAt(i);
			if (i % 2 == 0)
				c = Character.toUpperCase(c);
			else
				c = Character.toLowerCase(c);
			r += c;
		}
		return r;
	}

	public static String reverse(String s) {
		StringBuilder sb = new StringBuilder(s);
		sb.reverse();
		return sb.toString();
	}


	public static String pass_step5(String s) {
		// reverse the whole result.
		return reverse(s);
	}


	public static String playPass(String s, int n) {
		String r = s;
		r = pass_step1(r, n);
		r = pass_step2(r);
		r = pass_step3(r);
		r = pass_step4(r);
		r = pass_step5(r); 
		return r;
	}

	public static void main(String[] args)
	{
		assertEquals("4897 NkTrC Hq fT67 GjV Pq aP OqTh gOcE CoPcTi aO", PlayPass.playPass("MY GRANMA CAME FROM NY ON THE 23RD OF APRIL 2015", 2));
		assertEquals("!!!vPz fWpM J", PlayPass.playPass("I LOVE YOU!!!", 1));
    }


}
