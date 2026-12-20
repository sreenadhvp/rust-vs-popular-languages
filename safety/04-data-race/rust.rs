// The racy version does not compile (rust_compile_fail.rs). The version that compiles is correct.
use std::sync::atomic::{AtomicU64, Ordering};
use std::thread;
const N: u64 = 1_000_000;
fn main() {
    let counter = AtomicU64::new(0);
    thread::scope(|s| {
        for _ in 0..4 { s.spawn(|| for _ in 0..N { counter.fetch_add(1, Ordering::Relaxed); }); }
    });
    println!("Rust   : expected 4000000, got {}   <- always correct; racy code is rejected at compile time",
             counter.load(Ordering::Relaxed));
}
