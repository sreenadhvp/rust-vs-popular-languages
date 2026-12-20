public class Main {
    static final class Node { Node l, r; Node(Node l, Node r) { this.l = l; this.r = r; } }
    static Node make(int d) { return d == 0 ? new Node(null, null) : new Node(make(d - 1), make(d - 1)); }
    static long check(Node n) { return n.l == null ? 1 : 1 + check(n.l) + check(n.r); }
    public static void main(String[] args) {
        int N = args.length > 0 ? Integer.parseInt(args[0]) : 16;
        long stretch = check(make(N + 1));
        Node lng = make(N); long total = 0;
        for (int d = 4; d <= N; d += 2) { long it = 1L << (N - d + 4); for (long i = 0; i < it; i++) total += check(make(d)); }
        System.out.println("stretch=" + stretch + " total=" + total + " long=" + check(lng));
    }
}
