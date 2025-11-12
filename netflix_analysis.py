# netflix_analysis.py
import random
import difflib
import sys

# ----- SAMPLE DATABASE (30 MOVIES: English + Tamil) -----
netflix_db = [
    {"title": "Inception", "year": 2010, "language": "English", "genre": "Sci-Fi", "rating": "PG-13", "duration": "148 min",
     "director": "Christopher Nolan", "description": "A skilled thief enters dreams to steal secrets."},
    {"title": "Interstellar", "year": 2014, "language": "English", "genre": "Sci-Fi", "rating": "PG-13", "duration": "169 min",
     "director": "Christopher Nolan", "description": "Astronauts travel through a wormhole to find a new home for humanity."},
    {"title": "The Dark Knight", "year": 2008, "language": "English", "genre": "Action", "rating": "PG-13", "duration": "152 min",
     "director": "Christopher Nolan", "description": "Batman faces the Joker in a battle for Gotham's soul."},
    {"title": "Avatar", "year": 2009, "language": "English", "genre": "Adventure", "rating": "PG-13", "duration": "162 min",
     "director": "James Cameron", "description": "A marine on an alien planet torn between duty and conscience."},
    {"title": "Titanic", "year": 1997, "language": "English", "genre": "Romance", "rating": "PG-13", "duration": "195 min",
     "director": "James Cameron", "description": "Two lovers meet aboard the doomed RMS Titanic."},
    {"title": "The Matrix", "year": 1999, "language": "English", "genre": "Sci-Fi", "rating": "R", "duration": "136 min",
     "director": "Wachowski Sisters", "description": "A hacker discovers reality is a computer simulation."},
    {"title": "Gladiator", "year": 2000, "language": "English", "genre": "Action", "rating": "R", "duration": "155 min",
     "director": "Ridley Scott", "description": "A betrayed general fights for vengeance in ancient Rome."},
    {"title": "The Godfather", "year": 1972, "language": "English", "genre": "Crime", "rating": "R", "duration": "175 min",
     "director": "Francis Ford Coppola", "description": "The aging patriarch of a mafia family transfers control to his son."},
    {"title": "Fight Club", "year": 1999, "language": "English", "genre": "Drama", "rating": "R", "duration": "139 min",
     "director": "David Fincher", "description": "An office worker forms an underground fight club."},
    {"title": "Avengers: Endgame", "year": 2019, "language": "English", "genre": "Superhero", "rating": "PG-13", "duration": "181 min",
     "director": "Russo Brothers", "description": "The Avengers unite to reverse the damage caused by Thanos."},

    # Tamil Movies
    {"title": "Vikram", "year": 2022, "language": "Tamil", "genre": "Action", "rating": "UA", "duration": "173 min",
     "director": "Lokesh Kanagaraj", "description": "A retired agent takes down a drug syndicate with brutal precision."},
    {"title": "Master", "year": 2021, "language": "Tamil", "genre": "Action", "rating": "UA", "duration": "179 min",
     "director": "Lokesh Kanagaraj", "description": "A professor is sent to a juvenile home to reform students."},
    {"title": "Leo", "year": 2023, "language": "Tamil", "genre": "Action", "rating": "UA", "duration": "164 min",
     "director": "Lokesh Kanagaraj", "description": "A peaceful man is forced to face his violent past."},
    {"title": "Kaithi", "year": 2019, "language": "Tamil", "genre": "Thriller", "rating": "UA", "duration": "145 min",
     "director": "Lokesh Kanagaraj", "description": "A released prisoner helps cops fight a drug mafia overnight."},
    {"title": "Soorarai Pottru", "year": 2020, "language": "Tamil", "genre": "Drama", "rating": "U", "duration": "153 min",
     "director": "Sudha Kongara", "description": "A man dreams of making air travel affordable for everyone."},
    {"title": "Vada Chennai", "year": 2018, "language": "Tamil", "genre": "Crime", "rating": "A", "duration": "164 min",
     "director": "Vetrimaaran", "description": "A carrom player becomes entangled in the criminal underworld."},
    {"title": "Asuran", "year": 2019, "language": "Tamil", "genre": "Drama", "rating": "A", "duration": "141 min",
     "director": "Vetrimaaran", "description": "A farmer fights to protect his family from upper-caste oppression."},
    {"title": "Thuppakki", "year": 2012, "language": "Tamil", "genre": "Action", "rating": "UA", "duration": "165 min",
     "director": "AR Murugadoss", "description": "An army officer hunts terrorists in Mumbai."},
    {"title": "Theri", "year": 2016, "language": "Tamil", "genre": "Action", "rating": "UA", "duration": "157 min",
     "director": "Atlee", "description": "A cop goes undercover to protect his daughter."},
    {"title": "Mersal", "year": 2017, "language": "Tamil", "genre": "Action", "rating": "UA", "duration": "172 min",
     "director": "Atlee", "description": "A doctor fights corruption in the medical industry."},
]

# Add a few more to reach ~30
extra_movies = [
    {"title": "Tenet", "year": 2020, "language": "English", "genre": "Sci-Fi", "rating": "PG-13", "duration": "150 min",
     "director": "Christopher Nolan", "description": "A secret agent manipulates time to prevent World War III."},
    {"title": "Joker", "year": 2019, "language": "English", "genre": "Drama", "rating": "R", "duration": "122 min",
     "director": "Todd Phillips", "description": "A failed comedian descends into madness in Gotham."},
    {"title": "Beast", "year": 2022, "language": "Tamil", "genre": "Action", "rating": "UA", "duration": "155 min",
     "director": "Nelson Dilipkumar", "description": "A spy tries to rescue hostages in a mall taken over by terrorists."},
    {"title": "Jailer", "year": 2023, "language": "Tamil", "genre": "Action", "rating": "UA", "duration": "168 min",
     "director": "Nelson Dilipkumar", "description": "A father takes violent revenge after his son is kidnapped."},
    {"title": "KGF", "year": 2018, "language": "Tamil", "genre": "Action", "rating": "UA", "duration": "155 min",
     "director": "Prashanth Neel", "description": "A man rises from poverty to power in the gold mines of Kolar."}
]

netflix_db.extend(extra_movies)

# Precompute titles list for fuzzy matching
ALL_TITLES = [m["title"] for m in netflix_db]

# ----- FUNCTIONS -----
def find_movie(title):
    title_lower = title.strip().lower()
    for movie in netflix_db:
        if movie["title"].lower() == title_lower:
            return movie
    return None

def similar_movies(target, limit=3):
    same_genre = [m for m in netflix_db if m["genre"] == target["genre"] and m["title"] != target["title"]]
    return random.sample(same_genre, min(limit, len(same_genre))) if same_genre else []

def analyze_movie(movie):
    print(f"\n🎬 Movie Analysis for: {movie['title']}")
    print("-" * 60)
    print(f"Language : {movie['language']}")
    print(f"Genre    : {movie['genre']}")
    print(f"Director : {movie['director']}")
    print(f"Year     : {movie['year']}")
    print(f"Rating   : {movie['rating']}")
    print(f"Duration : {movie['duration']}")
    print(f"Summary  : {movie['description']}")
    # Insights
    current_year = 2025
    age = current_year - movie["year"]
    category = "Classic" if age > 10 else "Recent"
    print(f"\n📊 Insight: This is a {category} {movie['language']} {movie['genre']} film ({age} years old).")

    similars = similar_movies(movie)
    if similars:
        print("\n🎥 Similar Movies:")
        for s in similars:
            print(f"  - {s['title']} ({s['language']}, {s['genre']}, {s['year']})")
    else:
        print("\n❌ No similar movies found in database.")

def suggest_titles(partial, n=5):
    # fuzzy suggestions using difflib
    matches = difflib.get_close_matches(partial, ALL_TITLES, n, cutoff=0.4)
    # also include simple partial matches (case-insensitive)
    partial_lower = partial.lower()
    partial_matches = [t for t in ALL_TITLES if partial_lower in t.lower() and t not in matches]
    return matches + partial_matches[:n-len(matches)]

def list_movies(filter_lang=None):
    filtered = netflix_db if filter_lang is None else [m for m in netflix_db if m["language"].lower() == filter_lang.lower()]
    for m in filtered:
        print(f" - {m['title']} ({m['year']}, {m['language']}, {m['genre']})")
    print(f"\nTotal: {len(filtered)}")

# ----- CLI MENU -----
def main_menu():
    menu = """
===== NETFLIX ANALYSIS - MENU =====
1. Search movie by title
2. Show all English movies
3. Show all Tamil movies
4. Show all movies (brief)
5. Random movie analysis
6. Exit
===================================
Choose an option (1-6): """
    try:
        while True:
            choice = input(menu).strip()
            if choice == "1":
                q = input("Enter movie title (partial allowed): ").strip()
                if not q:
                    print("Enter a non-empty title.")
                    continue
                movie = find_movie(q)
                if movie:
                    analyze_movie(movie)
                else:
                    suggestions = suggest_titles(q, n=6)
                    if suggestions:
                        print("\n❌ Exact title not found. Did you mean:")
                        for i, s in enumerate(suggestions, 1):
                            print(f"  {i}. {s}")
                        pick = input("Enter number to select, or press Enter to cancel: ").strip()
                        if pick.isdigit() and 1 <= int(pick) <= len(suggestions):
                            sel = suggestions[int(pick)-1]
                            movie = find_movie(sel)
                            if movie:
                                analyze_movie(movie)
                            else:
                                print("Unexpected error: couldn't find the selected title.")
                        else:
                            print("Cancelled.")
                    else:
                        print("❌ Movie not found and no close matches.")
                input("\nPress Enter to return to menu...")
            elif choice == "2":
                print("\n--- English Movies ---")
                list_movies(filter_lang="English")
                input("\nPress Enter to return to menu...")
            elif choice == "3":
                print("\n--- Tamil Movies ---")
                list_movies(filter_lang="Tamil")
                input("\nPress Enter to return to menu...")
            elif choice == "4":
                print("\n--- All Movies (brief) ---")
                list_movies()
                input("\nPress Enter to return to menu...")
            elif choice == "5":
                m = random.choice(netflix_db)
                analyze_movie(m)
                input("\nPress Enter to return to menu...")
            elif choice == "6":
                print("Exiting. Peace ✌️")
                break
            else:
                print("Invalid choice. Enter a number 1-6.")
    except KeyboardInterrupt:
        print("\nInterrupted by user. Exiting.")
    except Exception as e:
        print(f"\nUnexpected error: {e}")
    finally:
        # keep console open if run by double-click in some IDEs; else this just exits normally
        try:
            input("\nPress Enter to close the program...")
        except Exception:
            pass

if __name__ == "__main__":
    main_menu()
