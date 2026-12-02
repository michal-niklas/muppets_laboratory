// Make sure your class is public
 public class FindUnique {
	public static double findUniq(double arr[]) {
		double x = arr[0];
		double y = arr[1];
		double z = arr[2];
		if (x == y && y == z) {
			for (int i = 3; i < arr.length; ++i)
				if (arr[i] != x)
					return arr[i];
		}
		if (x == y)
			return z;
		if (x == z)
			return y;
	return x;
    }
}
