// EXPECTED: does NOT compile.  error[E0382]: use of moved value: `data`
fn main() {
    let data = vec![1, 2, 3];
    drop(data);
    drop(data);   // second free - rejected
}
