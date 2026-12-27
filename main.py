# E-commerce Customer Eligibility Analyzer

amount = int(input("Enter order amount in Tomans: "))

member_answer = input(
    "Is the customer a club member? (yes/no): "
).strip().lower()

delay_answer = input(
    "Was the order delayed? (yes/no): "
).strip().lower()

cancel_answer = input(
    "Has the customer requested cancellation? (yes/no): "
).strip().lower()

is_club_member = member_answer == "yes"
has_delay = delay_answer == "yes"
is_cancelled = cancel_answer == "yes"

# Free shipping: amount is at least 1,000,000 OR customer is a member
free_shipping = (amount >= 1_000_000) or is_club_member

# Follow-up: cancellation OR (delay AND customer is not a member)
immediate_follow_up = is_cancelled or (has_delay and not is_club_member)

print("\n--- Results ---")
print(f"Eligible for free shipping? {free_shipping}")
print(f"Needs immediate follow-up? {immediate_follow_up}")
