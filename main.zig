// Bounded Factorial in Zig
// Features: Explicit block scoping, strict type safety, explicit error unions

const std = @import("std");

const MathError = error{ NegativeInput };

fn factorial(n: i64) MathError!u64 {
    if (n < 0) return MathError.NegativeInput; // Guard: explicit typed error
    var result: u64 = 1;
    var i: u64 = @intCast(n);
    while (i > 1) : (i -= 1) {
        result *= i;
    }
    return result;
}

pub fn main() !void {
    const result = try factorial(5);
    std.debug.print("Result: {}\n", .{result});
}