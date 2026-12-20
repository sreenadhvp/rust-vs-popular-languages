// EXPECTED: does NOT compile.
// error[E0499]/[E0373]: cannot borrow `counter` as mutable more than once / closure may outlive
use std::thread;
fn main() {
    let mut counter = 0u64;
    let mut hs = vec![];
    for _ in 0..4 {
        hs.push(thread::spawn(|| { for _ in 0..1_000_000 { counter += 1; } }));
    }
    for h in hs { h.join().unwrap(); }
    println!("{counter}");
}
