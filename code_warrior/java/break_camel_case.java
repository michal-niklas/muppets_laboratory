import org.junit.Test;
import static org.junit.Assert.assertEquals;
import org.junit.runners.JUnit4;

class Solution {
	public static String camelCase(String input) {
		String result = "";
		for (char c: input.toCharArray())
			{
			if (Character.isUpperCase(c))
				result += " ";
			result += c;
			}
		return result;
	}
}

public class SolutionTest {
    @Test
    public void tests() {
      assertEquals( "Incorrect", "camel Casing", Solution.camelCase("camelCasing"));
      assertEquals( "Incorrect", "camel Casing Test", Solution.camelCase("camelCasingTest"));
      assertEquals( "Incorrect", "camelcasingtest", Solution.camelCase("camelcasingtest"));
    }
}
