struct Node { l: Option<Box<Node>>, r: Option<Box<Node>> }
fn make(d: u32) -> Box<Node> {
    if d == 0 { Box::new(Node { l: None, r: None }) } else { Box::new(Node { l: Some(make(d - 1)), r: Some(make(d - 1)) }) }
}
fn check(n: &Node) -> u64 {
    1 + match (&n.l, &n.r) { (Some(l), Some(r)) => check(l) + check(r), _ => 0 }
}
fn main() {
    let n: u32 = std::env::args().nth(1).and_then(|s| s.parse().ok()).unwrap_or(16);
    let stretch = check(&make(n + 1));
    let long = make(n);
    let mut total = 0;
    let mut d = 4;
    while d <= n { for _ in 0..(1u64 << (n - d + 4)) { total += check(&make(d)); } d += 2; }
    println!("stretch={stretch} total={total} long={}", check(&long));
}
