"""Bug Attack: Challenge 7 (Bonus) - Ask the User (term 3, week 6, debugging)."""

# Goal: continue only if the user answers "yes".
# Bug: the parentheses after lower were missing, so the method itself was
# compared with "yes" and the result was always False.
# Fix: changed user_input.lower to user_input.lower().

def ask_user():
    user_input = input("Do you want to proceed? (yes/no): ")
    if user_input.lower() == "yes":
        print("Proceeding with the specific action...")
        # Add your specific action here
    else:
        print("No action taken.")


# Call the function
ask_user()
