public class Tortoise
{
    public static int[] secs_to_hms(int s0)
		{
		int h = 0;
		int m = 0;
		int s = s0;
		if (s > 59)
			{
			m = s / 60;
			s = s % 60;
			}
		if (m > 59)
			{
			h = m / 60;
			m = m % 60;
			}
		return new int[3] {h, m, s};
		}
 
  
  
	public static int[] Race(int v1, int v2, int g) 
	{
		if (v1 >= v2)
			return null;
		int s = (int)(3600.0  * g / (v2 - v1));
		return secs_to_hms(s);
	}
}
