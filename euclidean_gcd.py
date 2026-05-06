def compute_gcd(a: int, b: int) -> int:
    """
    Computes GCD of two integers using the Euclidean Algorithm.
    Parameters: a (int), b (int)
    Returns:    gcd (int)
    """
    remainder: int = 0          # integer variable declared inside function

    while b != 0:
        remainder = a % b       # store remainder
        a = b
        b = remainder

    return a                    # last non-zero value is the GCD


# -------------------------------------------------------------
# HELPER: Print step-by-step trace
# -------------------------------------------------------------
def gcd_steps(a: int, b: int) -> None:
    """Prints each division step of the Euclidean algorithm."""
    step: int = 1

    print(f"\n  Steps for GCD({a}, {b}):")
    print("  " + "-" * 38)

    while b != 0:
        quotient:  int = a // b
        remainder: int = a % b
        print(f"  Step {step}: {a} = {quotient} x {b} + {remainder}")
        a = b
        b = remainder
        step += 1

    print("  " + "-" * 38)
    print(f"  Remainder = 0  =>  GCD = {a}\n")


# =============================================================
#  MAIN PROGRAM — User Input
# =============================================================
def main():
    print("=" * 45)
    print("   EUCLIDEAN GCD ALGORITHM")
    print("=" * 45)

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
    gcd_steps(a, b)

    # --- Call our function ---
    result: int = compute_gcd(a, b)

    print(f"  Result:  GCD({a}, {b}) = {result}")
    print("\n" + "=" * 45 + "\n")


if __name__ == "__main__":
    main()
