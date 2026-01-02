// Write a Java program to find the frequency of each character in a given string.
// Approach: Convert the string to a character array, sort the array, 
// and then count the frequency of each character by iterating through the sorted array.

package arrays;
import java.util.Arrays;

public class CharFrequency{
    public static void main(String[] args) {
        String s ="XXYYZ";
        char[] chars = s.toCharArray();
        Arrays.sort(chars);
        int count = 1;

        for(int i=1; i< chars.length; i++){
            if(chars[i] == chars[i-1]){
                count++;
            }else{
                System.out.print(chars[i-1] + "" + count);
                count =1;
            }
            }
            //Print the last character and its count
        System.out.print(chars[chars.length - 1] + "" + count);
        }
    }

/*
The 'toCharArray()'' method in Java is a built-in function that converts a string to a sequence of characters. 
The length of the output array is equal to the length of the String

Line 11-: chars = s.toCharArray();
For input: "XXYYZ"
The array becomes: ['X', 'X', 'Y', 'Y', 'Z']

Line 12-: Arrays.sort(chars);
This line sorts the character array in ascending order.
After sorting: ['X', 'X', 'Y', 'Y', 'Z']

Line 13-: int count = 1;
We start counting from 1 because we have at least one occurrence of the first character -> "X"

Core Idea of the Loop-:
Compare the current character with the previous one
If they are same → increase count
If they are different → print previous character + count and reset count

Input-: ['X', 'X', 'Y', 'Y', 'Z']
| i | chars[i-1] | chars[i] | Action          | count | Output |
| - | ---------- | -------- | --------------- | ----- | ------ |
| 1 | X          | X        | same → count++  | 2     |        |
| 2 | X          | Y        | diff → print X2 | 1     | X2     |
| 3 | Y          | Y        | same → count++  | 2     | X2     |
| 4 | Y          | Z        | diff → print Y2 | 1     | X2Y2   |
At the end of the loop, we print the last character and its count separately since it won't be printed inside the loop.

Why Last Character is Printed Outside Loop?
-> Because:
Printing happens only when a change is detected
The last character never changes, so it’s never printed inside the loop
That’s why we add:
System.out.print(chars[chars.length - 1] + "" + count);

 */
