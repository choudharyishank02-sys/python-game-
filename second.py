import random

def play_game(best_scores):
    print("\n🎮 Welcome to the Number Guessing Game!")
    print("Select Difficulty Level:")
    print("1. Easy (1-10, 4 attempts)")
    print("2. Medium (1-10, 3 attempts)")
    print("3. Hard (1-10, 4 attempts)")
    
    choice = input("Enter your choice (1/2/3): ")
    
    
    if choice == '1':
        low, high = 1, 10
        attempts = 4
        difficulty = 'Easy'
    elif choice == '2':
        low, high = 1, 10
        attempts = 3
        difficulty = 'Medium'
    elif choice == '3':
        low, high = 1, 10
        attempts = 2
        difficulty = 'Hard'
    else:
        print("Invalid choice! Defaulting to Easy level.")
        low, high = 1, 50
        attempts = 10
        difficulty = 'Easy'
    
    number = random.randint(low, high)
    print(f"\nI have selected a number between {low} and {high}.")
    print(f"You have {attempts} attempts to guess it!")
    
    
    if best_scores[difficulty] != float('inf'):
        print(f"🏆 Best score for {difficulty}: {best_scores[difficulty]} attempts")
    
    
    remaining_low, remaining_high = low, high
    
    
    won = False
    for attempt in range(1, attempts + 1):
        try:
            guess = int(input(f"\nAttempt {attempt}: Enter your guess: "))
            
           
            
            if guess == number:
                print(f"🎉 Congratulations! You guessed the number in {attempt} attempts.")
                won = True
                
                
                if attempt < best_scores[difficulty]:
                    best_scores[difficulty] = attempt
                    print(f"🌟 NEW RECORD for {difficulty} difficulty!")
                
                break
            elif guess < number:
                print("📉 Too low! Try again.")
                remaining_low = max(remaining_low, guess + 1)
            else:
                print("📈 Too high! Try again.")
                remaining_high = min(remaining_high, guess - 1)
            
            
            remaining_attempts = attempts - attempt
            if remaining_attempts > 0:
                print(f"💡 Hint: The number is between {remaining_low} and {remaining_high}")
                print(f"⏳ {remaining_attempts} attempts remaining")
            
        except ValueError:
            print("❌ Invalid input! Please enter a valid number.")
            continue
    else:
        print(f"\n😢 Game Over! The correct number was {number}.")
    
    return won


def main():
   
    print("🎯 NUMBER GUESSING GAME WITH LEADERBOARD 🎯")
   
    
    
    total_games = 0
    total_wins = 0
    best_scores = {'Easy': float('inf'), 'Medium': float('inf'), 'Hard': float('inf')}
    
    while True:
        won = play_game(best_scores)
        total_games += 1
        if won:
            total_wins += 1
        
    
       
        print("📊 YOUR STATISTICS")
       
        print(f"Total Games Played: {total_games}")
        print(f"Total Wins: {total_wins}")
      
        print("\n🏆 LEADERBOARD (Best Scores):")
        for difficulty in ['Easy', 'Medium', 'Hard']:
            if best_scores[difficulty] != float('inf'):
                print(f"  {difficulty}: {best_scores[difficulty]} attempts")
            else:
                print(f"  {difficulty}: No record yet")
       
        
        again = input("\nDo you want to play again? (yes/y/no/n): ").lower()
        if again not in ['yes', 'y']:
           
            print("👋 Thanks for playing! Goodbye.")
            
            break

if __name__ == "__main__":
    main()
    