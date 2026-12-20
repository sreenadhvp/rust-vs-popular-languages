// EXPECTED: does NOT compile: `Option<&str>` must be unwrapped/matched before use (error E0599 or E0624 depending on Rust version)
fn find_user(n: &str) -> Option<&'static str> { if n == "alice" { Some("alice@example.com") } else { None } }
fn main() {
    let email = find_user("bob");
    println!("{}", email.len());
}
