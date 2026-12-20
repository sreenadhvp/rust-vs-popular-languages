// Rust has no null. "Maybe missing" is Option<T>, and the compiler forces you to handle it.
fn find_user(n: &str) -> Option<&'static str> { if n == "alice" { Some("alice@example.com") } else { None } }
fn main() {
    match find_user("bob") {
        Some(e) => println!("Rust   : length {}", e.len()),
        None => println!("Rust   : not found -> handled; forgetting the check is a compile error"),
    }
}
