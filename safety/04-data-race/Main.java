// Java compiles this race. `volatile` gives visibility, but ++ is still not atomic.
public class Main {
    static final int N = 1_000_000;
    static volatile int counter = 0;
    public static void main(String[] args) throws Exception {
        Thread[] ts = new Thread[4];
        for (int i = 0; i < 4; i++) { ts[i] = new Thread(() -> { for (int j = 0; j < N; j++) counter++; }); ts[i].start(); }
        for (Thread t : ts) t.join();
        System.out.println("Java   : expected 4000000, got " + counter + (counter == 4 * N ? "" : "   <- lost updates"));
    }
}
