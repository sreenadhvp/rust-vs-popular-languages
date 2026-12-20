// Rust: the same pattern done safely. The unsafe version is in rust_compile_fail.rs.
fn main() {
    let mut roles = vec![String::from("guest")];
    let first = roles[0].clone();      // own a copy (or finish using the borrow first)
    for _ in 0..100 { roles.push(String::from("admin")); }
    println!("Rust   : first role = \"{first}\"   <- correct; the dangling version does not compile");
}
