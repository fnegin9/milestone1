import json
import os
from datetime import datetime

# Sample movie db
MOVIES = {
    "action": [
        {"title": "The Dark Knight", "year": 2008, "rating": "PG-13", "score": 9.0},
        {"title": "Mad Max: Fury Road", "year": 2015, "rating": "R", "score": 8.1},
        {"title": "Inception", "year": 2010, "rating": "PG-13", "score": 8.8},
        {"title": "Die Hard", "year": 1988, "rating": "R", "score": 8.2},
        {"title": "Spider-Man: Into the Spider-Verse", "year": 2018, "rating": "PG", "score": 8.4}
    ],
    "comedy": [
        {"title": "The Grand Budapest Hotel", "year": 2014, "rating": "R", "score": 8.1},
        {"title": "Superbad", "year": 2007, "rating": "R", "score": 7.6},
        {"title": "Groundhog Day", "year": 1993, "rating": "PG", "score": 8.0},
        {"title": "The Big Lebowski", "year": 1998, "rating": "R", "score": 8.1},
        {"title": "Paddington 2", "year": 2017, "rating": "PG", "score": 7.8}
    ],
    "drama": [
        {"title": "The Shawshank Redemption", "year": 1994, "rating": "R", "score": 9.3},
        {"title": "Forrest Gump", "year": 1994, "rating": "PG-13", "score": 8.8},
        {"title": "The Pursuit of Happyness", "year": 2006, "rating": "PG-13", "score": 8.0},
        {"title": "A Beautiful Mind", "year": 2001, "rating": "PG-13", "score": 8.2},
        {"title": "Good Will Hunting", "year": 1997, "rating": "R", "score": 8.3}
    ],
    "scifi": [
        {"title": "Interstellar", "year": 2014, "rating": "PG-13", "score": 8.6},
        {"title": "The Matrix", "year": 1999, "rating": "R", "score": 8.7},
        {"title": "Blade Runner 2049", "year": 2017, "rating": "R", "score": 8.0},
        {"title": "E.T.", "year": 1982, "rating": "PG", "score": 7.9},
        {"title": "WALL-E", "year": 2008, "rating": "G", "score": 8.4}
    ],
    "horror": [
        {"title": "Get Out", "year": 2017, "rating": "R", "score": 7.7},
        {"title": "A Quiet Place", "year": 2018, "rating": "PG-13", "score": 7.5},
        {"title": "The Sixth Sense", "year": 1999, "rating": "PG-13", "score": 8.1},
        {"title": "Hereditary", "year": 2018, "rating": "R", "score": 7.3},
        {"title": "The Conjuring", "year": 2013, "rating": "R", "score": 7.5}
    ]
}

HISTORY_FILE = "recommendation_history.json"

def clear_screen():
    """Clear the terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def load_history():
    """Load recommendation history from file"""
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, 'r') as f:
                return json.load(f)
        except:
            return []
    return []

def save_to_history(genre, rating_filter, movies):
    """Save recommendations to history"""
    history = load_history()
    entry = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "genre": genre,
        "rating_filter": rating_filter,
        "movies": [m["title"] for m in movies]
    }
    history.append(entry)
    with open(HISTORY_FILE, 'w') as f:
        json.dump(history, f, indent=2)

def print_header():
    print("=" * 70)
    print("🎬 MOVIE RECOMMENDATION 🎬")
    print("=" * 70)
    print("\nWelcome! This program helps you find the best movies based on your")
    print("preferences. You can:")
    print("  • Get personalized recommendations by genre")
    print("  • Filter by rating (G, PG, PG-13, R)")
    print("  • View past recommendations")
    print("\n Why use this program? Save time finding the next movie to watch!")
    print(" Takes less than 1 minute to get recommendations")
    print("=" * 70)

def get_menu_choice():
    """Display main menu and get user choice"""
    print("\n📋 MAIN MENU:")
    print("  1. Get movie recommendations")
    print("  2. View recommendation history")
    print("  3. Help / How to use")
    print("  4. Exit")
    print("\n What would you like to do? (Enter 1-4): ", end="")
    
    choice = input().strip()
    return choice

def show_help():
    """Show help information"""
    clear_screen()
    print("\n HOW TO USE THIS APP")
    print("=" * 70)
    print("\nThis app works as a simple menu:")
    print("\n • Choose an option by typing the number and pressing Enter")
    print("    • Follow the prompts to select your preferences")
    print("    • View your personalized movie recommendations")
    print("    • Use 'back' or 'b' at any prompt to return to the previous step")
    print("    • Type 'quit' or 'q' at any time to exit safely")
    print("\n Note: All inputs are case-insensitive")
    print("\nPress Enter to return to main menu...")
    input()

def get_genre_choice():
    """Get genre selection from user"""
    genres = list(MOVIES.keys())
    
    print("\n🎭 SELECT A GENRE:")
    for i, genre in enumerate(genres, 1):
        print(f"  {i}. {genre.title()}")
    
    print("\n You can type the number OR the genre name")
    print("   Type 'back' or 'b' to return to main menu")
    print("   Type 'quit' or 'q' to exit")
    print("\n Your choice: ", end="")
    
    choice = input().strip().lower()
    
    if choice in ['back', 'b']:
        return None
    if choice in ['quit', 'q']:
        confirm_quit()
        return None
    
    # Accept number or genre name
    if choice.isdigit():
        idx = int(choice) - 1
        if 0 <= idx < len(genres):
            return genres[idx]
    
    # Check if they typed the genre name
    for genre in genres:
        if genre.lower() == choice:
            return genre
    
    print("Invalid choice. Please try again.")
    input("Press Enter to continue...")
    return get_genre_choice()

def get_rating_filter():
    """Get rating filter from user"""
    print("\n⭐ FILTER BY RATING (Optional):")
    print("  1. G - General Audiences")
    print("  2. PG - Parental Guidance Suggested")
    print("  3. PG-13 - Parents Strongly Cautioned")
    print("  4. R - Restricted")
    print("  5. No filter (show all ratings)")
    
    print("\n You can type the number OR the rating code (e.g., 'PG-13')")
    print("   Type 'back' or 'b' to return to genre selection")
    print("   Type 'quit' or 'q' to exit")
    print("\n Your choice: ", end="")
    
    choice = input().strip().upper()
    
    if choice in ['BACK', 'B']:
        return "BACK"
    if choice in ['QUIT', 'Q']:
        confirm_quit()
        return "BACK"
    
    ratings = {'1': 'G', '2': 'PG', '3': 'PG-13', '4': 'R', '5': None}
    
    if choice in ratings:
        return ratings[choice]
    if choice in ['G', 'PG', 'PG-13', 'R']:
        return choice
    
    print(" Invalid choice. Please try again.")
    input("Press Enter to continue...")
    return get_rating_filter()

def display_recommendations(genre, rating_filter):
    """Display movie recommendations"""
    clear_screen()
    print("\n YOUR RECOMMENDATIONS")
    print("=" * 70)
    
    movies = MOVIES[genre]
    
    # Filter by rating if specified
    if rating_filter:
        movies = [m for m in movies if m["rating"] == rating_filter]
    
    if not movies:
        print(f"\n No {genre} movies found with rating '{rating_filter}'")
        print("   Try a different rating filter or genre.")
    else:
        print(f"\n Top {genre.title()} movies", end="")
        if rating_filter:
            print(f" (Rated {rating_filter}):", end="")
        print("\n")
        
        for i, movie in enumerate(movies[:5], 1):
            print(f"  {i}. {movie['title']} ({movie['year']})")
            print(f"     Rating: {movie['rating']} | Score: {movie['score']}/10")
            print()
        
        # Save to history
        save_to_history(genre, rating_filter or "All", movies[:5])
    
    print("\n" + "=" * 70)
    input("\nPress Enter to return to main menu...")

def view_history():
    """Display recommendation history"""
    clear_screen()
    print("\n YOUR RECOMMENDATION HISTORY")
    print("=" * 70)
    
    history = load_history()
    
    if not history:
        print("\n No recommendation history yet.")
        print("   Get some recommendations first!")
    else:
        print(f"\n You have {len(history)} past recommendation session(s):\n")
        
        for i, entry in enumerate(reversed(history[-10:]), 1):  # Show last 10
            print(f"{i}. {entry['timestamp']}")
            print(f"   Genre: {entry['genre'].title()} | Rating: {entry['rating_filter']}")
            print(f"   Movies: {', '.join(entry['movies'][:3])}")
            if len(entry['movies']) > 3:
                print(f"           ...and {len(entry['movies']) - 3} more")
            print()
        
        if len(history) > 10:
            print(f" Showing last 10 of {len(history)} sessions")
    
    print("=" * 70)
    input("\nPress Enter to return to main menu...")

def confirm_quit():
    print("\n Are you sure you want to exit? (y/n): ", end="")
    confirm = input().strip().lower()
    if confirm in ['y', 'yes']:
        print("\n Thanks for using Movie Recommendation Program!")
        print("   Your history has been saved. See you next time!")
        exit(0)

def main():
    """Main application loop"""
    while True:
        clear_screen()
        print_header()
        
        choice = get_menu_choice()

        if choice == '1':
            # Get recommendations
            clear_screen()
            print_header()
            
            genre = get_genre_choice()
            if genre is None:
                continue
            
            rating = get_rating_filter()
            if rating == "BACK":
                continue
            
            display_recommendations(genre, rating)
            
        elif choice == '2':
            view_history()
            
        elif choice == '3':
            show_help()
            
        elif choice == '4' or choice.lower() in ['quit', 'q']:
            confirm_quit()
            
        else:
            print("\n Invalid choice. Please enter 1-4.")
            input("Press Enter to continue...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n  Interrupted! Exiting safely...")
        print(" Your history has been saved. Goodbye!")
        exit(0)