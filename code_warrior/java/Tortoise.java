import static org.junit.Assert.*;
import org.junit.Test;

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
		return new int[] {h, m, s};
		}

    public static int[] race(int v1, int v2, int g)
		{
		if (v1 >= v2)
			return null;
		int s = (int)(3600.0  * g / (v2 - v1));
		return secs_to_hms(s);
		}
	}



	public static void main(String[] args)
        System.out.println("Basic Tests");
        assertArrayEquals(new int[]{0, 32, 18}, Tortoise.race(720, 850, 70));
        assertArrayEquals(new int[]{3, 21, 49}, Tortoise.race(80, 91, 37));
        assertArrayEquals(new int[]{2, 0, 0}, Tortoise.race(80, 100, 40));
    }
}
