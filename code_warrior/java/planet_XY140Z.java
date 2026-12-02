import java.math.BigInteger;

public class planet_XY140Z {

	public static BigInteger finance2(int n) {
	double r = n*(n+1.0)*(n+2.0)/2.0;
    long lr = (long)r;
    return new BigInteger(String.valueOf(lr));
	}
	
	public static BigInteger finance(int n) {
		//return n*(n+1)*(n+2)/2
		return BigInteger.valueOf(n).multiply(BigInteger.valueOf(n+1)).multiply(BigInteger.valueOf(n+2)).divide(BigInteger.valueOf(2));
	}

    public static void main(String[] args)
    {
		for (int i = 0; i < 10; ++i)
			System.out.println("" + i + ": " + finance(i)+ "\t\t" + finance2(i));
	}
}
