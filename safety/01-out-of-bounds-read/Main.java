// Java: bounds-checked at runtime -> ArrayIndexOutOfBoundsException.
public class Main {
    public static void main(String[] args) {
        byte[] username = {'a', 'l', 'i', 'c', 'e', 0, 0, 0};
        System.out.print("Java   : ");
        try {
            for (int i = 0; i < 24; i++) { byte ch = username[i]; System.out.print(ch == 0 ? '.' : (char) ch); }
        } catch (ArrayIndexOutOfBoundsException e) {
            System.out.println("   <- exception at index 8, nothing leaked");
        }
    }
}
