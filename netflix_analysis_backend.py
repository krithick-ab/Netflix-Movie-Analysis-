# netflix_analysis_backend.py
import pandas as pd

# Load dataset
_df = pd.read_csv("netflix_titles.csv")
# Basic cleaning & safe columns
_df['title'] = _df['title'].astype(str)
_df['type'] = _df.get('type', '').astype(str)
_df['listed_in'] = _df.get('listed_in', '').astype(str)
_df['director'] = _df.get('director', '').astype(str)
_df['country'] = _df.get('country', '').astype(str)
_df['rating'] = _df.get('rating', '').astype(str)
_df['description'] = _df.get('description', '').astype(str)
_df['release_year'] = pd.to_numeric(_df.get('release_year', pd.Series()), errors='coerce')
_df.fillna('', inplace=True)

def get_all_genres():
    """Return sorted unique primary genres (first token from listed_in)"""
    genres = set()
    for v in _df['listed_in'].unique():
        if not v:
            continue
        parts = [x.strip() for x in str(v).split(',')]
        for p in parts:
            if p:
                genres.add(p)
    return sorted(genres)

def get_all_countries():
    vals = set()
    for v in _df['country'].unique():
        if not v:
            continue
        parts = [x.strip() for x in str(v).split(',')]
        for p in parts:
            if p:
                vals.add(p)
    return sorted(vals)

def get_all_languages():
    # dataset may not have explicit language column; try 'language' or use country as proxy
    if 'language' in _df.columns and _df['language'].any():
        langs = _df['language'].astype(str).unique()
        return sorted([l for l in langs if l])
    return []

def get_all_ratings():
    return sorted([r for r in _df['rating'].unique() if r])

def get_recent_movies(preferred_years=(2025, 2021), n=12):
    """Return recent movies: try preferred_years in order, else newest available."""
    for year in preferred_years:
        candidate = _df[(_df['type'].str.lower() == 'movie') & (_df['release_year'] == year)]
        if not candidate.empty:
            return candidate.sort_values('release_year', ascending=False).head(n).to_dict(orient='records')
    # fallback to newest available movies
    candidate = _df[_df['type'].str.lower() == 'movie']
    if candidate.empty:
        return []
    candidate = candidate.sort_values('release_year', ascending=False).head(n)
    return candidate.to_dict(orient='records')

def search_movies(query, limit=200):
    """Return list of movies whose title contains the query (case-insensitive)."""
    q = str(query).strip().lower()
    if not q:
        return []
    matched = _df[_df['title'].str.lower().str.contains(q, na=False)]
    return matched.head(limit).to_dict(orient='records')

def get_movie_details(title):
    """Exact title match (case-insensitive). Returns empty list if none."""
    t = str(title).strip().lower()
    if not t:
        return []
    matched = _df[_df['title'].str.lower() == t]
    return matched.to_dict(orient='records')

def find_similar_movies_by_title(title, limit=10):
    """Find similar movies by genre (primary) and director. If exact title not found, returns [].
       Similarity: share primary genre OR same director."""
    t = str(title).strip().lower()
    if not t:
        return []
    exact = _df[_df['title'].str.lower() == t]
    if exact.empty:
        # try partial match first
        partial = _df[_df['title'].str.lower().str.contains(t, na=False)]
        if partial.empty:
            return []
        exact = partial.head(1)
    row = exact.iloc[0]
    primary_genre = ''
    if row['listed_in']:
        primary_genre = str(row['listed_in']).split(',')[0].strip()
    director = row['director'].split(',')[0].strip() if row['director'] else ''
    similar = _df[_df['title'].str.lower() != row['title'].lower()]
    cond = pd.Series([False]*len(similar), index=similar.index)
    if primary_genre:
        cond = cond | similar['listed_in'].str.contains(primary_genre, na=False)
    if director:
        cond = cond | similar['director'].str.contains(director, na=False)
    res = similar[cond].drop_duplicates(subset=['title'])
    return res.head(limit).to_dict(orient='records')

def explore_filter(genre=None, country=None, language=None, rating=None, limit=500):
    """Filter by any combination of genre, country, language, rating."""
    df = _df.copy()
    if genre:
        df = df[df['listed_in'].str.contains(genre, case=False, na=False)]
    if country:
        df = df[df['country'].str.contains(country, case=False, na=False)]
    if language and 'language' in df.columns:
        df = df[df['language'].str.contains(language, case=False, na=False)]
    if rating:
        df = df[df['rating'].str.contains(rating, case=False, na=False)]
    return df.head(limit).to_dict(orient='records')
