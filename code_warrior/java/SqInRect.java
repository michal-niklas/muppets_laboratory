import static org.junit.jupiter.api.Assertions.assertEquals;

import org.junit.jupiter.api.Test;

import java.util.*;

public class SqInRect {
	
	public static List<Integer> sqInRect(int lng, int wdth) {
		if (lng == wdth)
			return null;
		List<Integer> result = new ArrayList<Integer>();
		while (true)
			{
			if (lng == wdth)
				{
				result.add(lng);
				break;
				}
			if (lng < wdth)
				{
				result.add(lng);
				wdth -= lng;
				}
			if (wdth < lng)
				{
				result.add(wdth);
				lng -= wdth;
				}
			if (wdth == 1)
				{
				for (int i = 0; i < lng; ++i)
					result.add(1);
				break;
				}
			if (lng == 1)
				{
				for (int i = 0; i < wdth; ++i)
					result.add(1);
				break;
				}
			}
		return result;
	}



	@Test
	public void test1() {
		assertEquals(new ArrayList<Integer>(Arrays.asList(3, 2, 1, 1)), SqInRect.sqInRect(5, 3));
	}
	@Test
	public void test2() {
		assertEquals(null, SqInRect.sqInRect(5, 5));
	}

	public static void main(String[] args)
		{
		SqInRect o = new SqInRect();
		o.test1();
		o.test2();
		} // main

}





