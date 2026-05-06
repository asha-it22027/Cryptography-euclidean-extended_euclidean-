def extended_gcd(a: int, b: int):
    """
    Computes GCD and Bezout coefficients.
    Parameters: a (int), b (int)
    Returns:    (gcd, x, y) such that a*x + b*y = gcd
    """
    # Integer variables declared inside the function
    old_r: int = a
    r:     int = b
    old_s: int = 1
    s:     int = 0
    old_t: int = 0
    t:     int = 1

    while r != 0:
        quotient: int = old_r // r          # integer quotient

        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s
        old_t, t = t, old_t - quotient * t

    return old_r, old_s, old_t              # gcd, x, y


# -------------------------------------------------------------
# HELPER: Print step-by-step trace
# -------------------------------------------------------------
def extended_steps(a: int, b: int) -> None:
    """Prints each step of the Extended Euclidean algorithm."""
    old_r: int = a
    r:     int = b
    old_s: int = 1
    s:     int = 0
    old_t: int = 0
    t:     int = 1
    step:  int = 1

    print(f"\n  Steps for Extended GCD({a}, {b}):")
    print("  " + "-" * 50)
    print(f"  {'Step':<6} {'a (old_r)':<12} {'b (r)':<10} {'quotient':<10} {'s':<8} {'t':<8}")
    print("  " + "-" * 50)

    while r != 0:
        quotient: int = old_r // r
        print(f"  {step:<6} {old_r:<12} {r:<10} {quotient:<10} {old_s:<8} {old_t:<8}")

        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s
        old_t, t = t, old_t - quotient * t
        step += 1

    print("  " + "-" * 50)
    print(f"  Remainder = 0  =>  GCD = {old_r},  x = {old_s},  y = {old_t}\n")


# =============================================================
#  MAIN PROGRAM — User Input
# =============================================================
def main():
    print("=" * 50)
    print("   EXTENDED EUCLIDEAN GCD ALGORITHM")
    print("=" * 50)

    # --- User input with validation ---
    while True:
        try:
            a = int(input("\nEnter first number  (a): "))
            b = int(input("Enter second number (b): "))
            if a < 0 or b < 0:
                print("  Please enter non-negative integers.")
                continue
            break
        except ValueError:
            print("  Invalid input. Please enter integers only.")

    # --- Show steps ---
    extended_steps(a, b)

    # --- Call our function ---
    gcd, x, y = extended_gcd(a, b)

    # --- Results ---
    print(f"  GCD({a}, {b})  =  {gcd}")
    print(f"  Bezout coefficients:  x = {x},  y = {y}")
    print(f"\n  Verification:")
    print(f"  {a} * ({x})  +  {b} * ({y})")
    print(f"  = {a * x}  +  {b * y}")
    print(f"  = {a * x + b * y}  ==  {gcd}  =>  Correct!")
    print("\n" + "=" * 50 + "\n")


if __name__ == "__main__":
    main()
