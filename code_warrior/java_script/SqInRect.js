import static org.junit.jupiter.api.Assertions.assertEquals;

import org.junit.jupiter.api.Test;

import java.util.*;

public class SqInRect {
	
	public static List<Integer> sqInRect(int lng, int wdth) {
function sqInRect(lng, wdth){
		if (lng == wdth)
			return null;
		var result = [];
		while (true)
			{
			if (lng == wdth)
				{
				result.push(lng);
				break;
				}
			if (lng < wdth)
				{
				result.push(lng);
				wdth -= lng;
				}
			if (wdth < lng)
				{
				result.push(wdth);
				lng -= wdth;
				}
			if (wdth == 1)
				{
				for (var i = 0; i < lng; ++i)
					result.push(1);
				break;
				}
			if (lng == 1)
				{
				for (var i = 0; i < wdth; ++i)
					result.push(1);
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





