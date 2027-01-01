# LESSON GUIDE: The program reads one guess, checks its range, then compares it
# with the secret number. In an if/elif/else chain, Python runs only the first
# matching branch. Try values below 1, above 10, below 6, above 6, and equal to
# 6 to see how each branch handles a different case.
# LESSON: Comparisons and mutually exclusive decisions
# The secret number is set to 6. input() gives us text, and int() changes the
# guess into a whole number. The player must type a number for this example.
secret_number = 6
message = None

# Getting user guesses
user_guess = int(input("Enter Guess The Number (1-10): "))

# Check the allowed range first so an invalid guess cannot be mistaken for an
# ordinary high or low guess. Each elif is checked only if earlier checks fail.
# "or" is a logical operator which means "either this or that".
if user_guess > 10 or user_guess < 1:
    message = "Invalid! Try a number from 1 to 10."
elif user_guess > secret_number:
    message = "Too high! Try a lower number."
elif user_guess < secret_number:
    message = "Too low! Try a higher number."
else:
    message = "Congratulations! You guessed correctly!"

# Display the message selected by the single decision chain above.
print(message)
