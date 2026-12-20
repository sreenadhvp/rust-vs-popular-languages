// EXPECTED: does NOT compile.  error[E0381]: used binding `secret` isn't initialized
fn main() {
    let secret: [u8; 16];
    println!("{:?}", secret);
}
