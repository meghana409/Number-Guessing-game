import random

def get_difficulty():
    print("\nSelect Difficulty:")
    print("1. Easy (1-10)")
    print("2. Medium (1-50)")
    print("3. Hard (1-100)")
    
    while True:
        choice = input("Enter choice (1, 2, or 3): ")
        if choice == '1': return 10
        if choice == '2': return 50
        if choice == '3': return 100
        print("Invalid selection. Please pick 1, 2, or 3.")

def play_game():
    best_score = float('inf')  # Start with infinity for the comparison
    
    while True:
        max_range = get_difficulty()
        secret_number = random.randint(1, max_range)
        attempts = 0
        guess = None
        
        print(f"\n--- New Game! I'm thinking of a number between 1 and {max_range} ---")
        
        # Core Game Loop
        while guess != secret_number:
            try:
                guess = int(input("Enter your guess: "))
                attempts += 1
                
                if guess < secret_number:
                    print("Too low! Try again.")
                elif guess > secret_number:
                    print("Too high! Try again.")
                else:
                    print(f"🎉 Correct! It took you {attempts} attempts.")
                    
                    # Track Best Score
                    if attempts < best_score:
                        best_score = attempts
                        print(f"🏆 New Personal Best: {best_score} attempts!")
                    else:
                        print(f"Current Best Score: {best_score}")
            
            except ValueError:
                print("Please enter a valid whole number.")

        # Replay Option
        replay = input("\nWould you like to play again? (y/n): ").lower()
        if replay != 'y':
            print("Thanks for playing! Goodbye.")
            break

if __name__ == "__main__":
    play_game()