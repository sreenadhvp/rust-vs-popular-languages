// EXPECTED: does NOT compile.
// error[E0502]: cannot borrow `roles` as mutable because it is also borrowed as immutable
fn main() {
    let mut roles = vec![String::from("guest")];
    let first = &roles[0];                        // borrow into the vector
    for _ in 0..100 { roles.push(String::from("admin")); }   // may reallocate -> rejected
    println!("{first}");
}
