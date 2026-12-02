/* 
There are some problem with your code:

Do not use the same name for the method and for the variable. You have method `getWholeNumber` and variable with the same name. Use other name like `result`.

When you write `" and the character for this is a(n) " + printCharacter());` you call `printCharacter()` method, but this method do not return any value. In its bodu you have already printed result, so I changed this method to `getCharacter()`

Changed code:

*/

	import java.util.Scanner;

		class ascii {

		public static int getWholeNumber() {
			int result;
			System.out.println("Enter a whole number, one that does not have a decimal point: ");
			Scanner input = new Scanner(System.in);
			result = input.nextInt();
			return result;
		}

		public static void printCharacter(int code) {
			char letter = (char) code;
			System.out.println(letter);
		}

		public static void main(String[] args) {
			System.out.println("*** You will enter values in the range of 33-126 for the whole numbers and 33.0-126.0 for the real numbers***");
			System.out.println("");
			int code = getWholeNumber();
			System.out.print("The number is " + code + " and the character for this is a(n) ");
			printCharacter(code);
		}

	}
