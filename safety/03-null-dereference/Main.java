public class Main {
    static String findUser(String n) { return n.equals("alice") ? "alice@example.com" : null; }
    public static void main(String[] args) {
        try {
            String email = findUser("bob");
            System.out.println(email.length());
        } catch (NullPointerException e) {
            System.out.println("Java   : NullPointerException at runtime (compiled fine)");
        }
    }
}
