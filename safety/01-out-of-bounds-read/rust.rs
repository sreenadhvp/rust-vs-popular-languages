// Rust: every index is bounds-checked; the read stops at the buffer edge.
struct Account { username: [u8; 8], #[allow(dead_code)] password: [u8; 16] }
fn main() {
    let a = Account { username: *b"alice\0\0\0", password: *b"hunter2-secret\0\0" };
    std::panic::set_hook(Box::new(|_| {}));
    print!("Rust   : ");
    let r = std::panic::catch_unwind(|| {
        for i in 0..24 { let ch = a.username[i]; print!("{}", if ch == 0 { '.' } else { ch as char }); }
    });
    if r.is_err() { println!("   <- stopped at index 8 (panic), nothing leaked"); }
}
