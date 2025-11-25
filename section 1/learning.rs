use std::io;

fn main() {
    let mut input = String::new();
    io::stdin().read_line(&mut input).unwrap();

    let x: u8 = input.trim().parse().unwrap();
    let y = x.wrapping_add(10);
    println!("Result: {}", y);
}
