# app.py
from flask import Flask, render_template, request
import netflix_analysis_backend as backend

app = Flask(__name__, static_folder="static", template_folder="templates")

@app.route("/", methods=["GET", "POST"])
def index():
    # default values
    query = ""
    mode = "details"   # "details" or "similar" or "explore"
    results = []
    recent = backend.get_recent_movies()

    # Explore filter options for dropdowns
    genres = backend.get_all_genres()
    countries = backend.get_all_countries()
    languages = backend.get_all_languages()
    ratings = backend.get_all_ratings()

    if request.method == "POST":
        form = request.form
        mode = form.get("mode", "details")
        if mode == "explore":
            genre = form.get("genre") or None
            country = form.get("country") or None
            language = form.get("language") or None
            rating = form.get("rating") or None
            results = backend.explore_filter(genre=genre, country=country, language=language, rating=rating)
        else:
            query = form.get("query", "").strip()
            if query:
                if mode == "similar":
                    results = backend.find_similar_movies_by_title(query)
                else:
                    # details mode returns all partial matches
                    results = backend.search_movies(query)

    return render_template("index.html",
                           recent=recent,
                           results=results,
                           query=query,
                           mode=mode,
                           genres=genres,
                           countries=countries,
                           languages=languages,
                           ratings=ratings)

if __name__ == "__main__":
    app.run(debug=True)
