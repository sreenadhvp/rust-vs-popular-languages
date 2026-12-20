public class Main {
    public static void main(String[] args) {
        int n = args.length > 0 ? Integer.parseInt(args[0]) : 50_000_000;
        boolean[] p = new boolean[n + 1];
        java.util.Arrays.fill(p, 2, n + 1, true);
        for (long i = 2; i * i <= n; i++) if (p[(int) i]) for (long j = i * i; j <= n; j += i) p[(int) j] = false;
        long c = 0; for (boolean b : p) if (b) c++;
        System.out.println(c);
    }
}
