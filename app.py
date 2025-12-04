import streamlit as st
import pandas as pd
import requests
from urllib.parse import quote

## tmdb api get

TMDB_API_KEY = "b5bf1b642e71f8059ee48bd5e241d65c"

st.markdown("""
<style>

/* MAIN BACKGROUND */
.main {
    background-color: #0d0d0d !important;
}

/* TEXT COLOR */
body, .stMarkdown, .stText, .st-expander, .st-bb, .st-at, .st-cp, .st-co, div, span, p, h1, h2, h3, h4 {
    color: white !important;
}

/* EXPANDER */
details > summary {
    background-color: #1a1a1a !important;
    color: white !important;
    padding: 10px;
    border-radius: 8px;
    border: 1px solid #333;
}

details {
    background-color: #111 !important;
    border-radius: 8px;
    margin-bottom: 10px;
    border: 1px solid #444;
}

/* MOVIE CARDS */
.movie-card {
    background-color: #1a1a1a;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #333;
}

/* BUTTONS */
div.stButton > button {
    background-color: #222 !important;
    color: white !important;
    border-radius: 8px;
    border: 1px solid #444;
}
div.stButton > button:hover {
    background-color: #333 !important;
}

/* REMOVE EXTRA PADDING */
.block-container {
    padding-top: 1rem;
    padding-bottom: 1rem;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&family=Montserrat:wght@600;700&display=swap" rel="stylesheet">

<style>
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif !important;
}
h1, h2, h3, h4, h5, h6 {
    font-family: 'Montserrat', sans-serif !important;
    font-weight: 700 !important;
    letter-spacing: -0.5px;
}
section[data-testid="stSidebar"] * {
    font-family: 'Inter', sans-serif !important;
}
.stButton>button {
    font-family: 'Montserrat', sans-serif !important;
    font-weight: 600 !important;
    letter-spacing: 0.5px;
}
table {
    font-family: 'Inter', sans-serif !important;
    font-size: 0.9rem;
}
</style>
""", unsafe_allow_html=True)


# get movie function
@st.cache_data(show_spinner=False)
def get_poster_url(title):
    """Return poster URL from TMDb API."""
    search_url = (
        f"https://api.themoviedb.org/3/search/movie"
        f"?api_key={TMDB_API_KEY}&query={quote(title)}"
    )

    # CALL THE API ← (this was missing)
    response = requests.get(search_url).json()

    # Now check the result
    if not response.get("results"):
        return None
    
    movie = response["results"][0]

    poster_path = movie.get("poster_path")
    if not poster_path:
        return None
    
    return f"https://image.tmdb.org/t/p/w500{poster_path}"


# get movie details key
@st.cache_data(show_spinner=False)
def get_movie_details(title):
    url = (
        f"https://api.themoviedb.org/3/search/movie"
        f"?api_key={TMDB_API_KEY}&query={quote(title)}"
    )
    response = requests.get(url).json()

    if not response.get("results"):
        return None

    movie = response["results"][0]

    # second API call for full details
    movie_id = movie["id"]
    details_url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={TMDB_API_KEY}"
    details = requests.get(details_url).json()

    return {
        "overview": details.get("overview", "No description available."),
        "genres": [g["name"] for g in details.get("genres", [])],
        "runtime": details.get("runtime", "N/A"),
        "tagline": details.get("tagline", ""),
    }


# Example movie data (you can customize this!)
movies = [
    {"title": "The Conjuring: Last Rites", "year": 2025, "rating": 2.8, "director": "Michael Chaves"},
    {"title": "Weapons", "year": 2025, "rating": 3.7, "director": "Zach Cregger"},
    {"title": "The Fantastic Four: First Steps", "year": 2025, "rating": 3.4, "director": "Matt Shakman"},
    {"title": "Superman", "year": 2025, "rating": 3.9, "director": "James Gunn"},
    {"title": "Gladiator 2", "year": 2024, "rating": 3.3, "director": "Ridley Scott"},
    {"title": "Deadpool and Wolverine", "year": 2024, "rating": 3.5, "director": "Shawn Levy"},
    {"title": "Trap", "year": 2024, "rating": 2.6, "director": "M. Night Shyamalan"},
    {"title": "A Quiet Place: Day One", "year": 2024, "rating": 3.1, "director": "Michael Sarnoski"},
    {"title": "Despicable Me 4", "year": 2024, "rating": 2.7, "director": "Chris Renaud"},
    {"title": "Inside Out 2", "year": 2024, "rating": 3.6, "director": "Kelsey Mann"},
    {"title": "Kingdom of the Planet of the Apes", "year": 2024, "rating": 3.3, "director": "Wes Ball"},
    {"title": "Dune: Part 2", "year": 2024, "rating": 4.4, "director": "Dennis Villeneuve"},
    {"title": "The Hunger Games: The Ballad of Songbirds & Snakes", "year": 2023, "rating": 3.6, "director": "Francis Lawrence"},
    {"title": "Five Nights at Freddy's", "year": 2023, "rating": 2.6, "director": "Emma Tammi"},
    {"title": "Dumb Money", "year": 2023, "rating": 3.3, "director": "Craig Gillespie"},
    {"title": "Blue Beetle", "year": 2023, "rating": 2.9, "director": "Ángel Manuel Soto"},
    {"title": "Barbie", "year": 2023, "rating": 3.7, "director": "Greta Gerwig"},
    {"title": "Mission: Impossible - Dead Reckoning", "year": 2023, "rating": 3.7, "director": "Christopher McQuarrie"},
    {"title": "Spider-Man: Across the Spider-Verse", "year": 2023, "rating": 4.4, "director": "Joaquim Dos Santos"},
    {"title": "Guardians of the Galaxy Vol. 3", "year": 2023, "rating": 4.0, "director": "James Gunn"},
    {"title": "The Super Mario Bros. Movie", "year": 2023, "rating": 3.2, "director": "Aaron Horvath"},
    {"title": "Air", "year": 2023, "rating": 3.6, "director": "Ben Affleck"},
    {"title": "John Wick: Chapter 4", "year": 2023, "rating": 3.9, "director": "Chad Stahelski"},
    {"title": "Ant-Man and the Wasp: Quantumania", "year": 2023, "rating": 2.2, "director": "Peyton Reed"},
    {"title": "Avatar: The Way of Water", "year": 2022, "rating": 3.6, "director": "James Cameron"},
    {"title": "Puss in Boots: The Last Wish", "year": 2022, "rating": 4.1, "director": "Joel Crawford"},
    {"title": "Black Panther: Wakanda Forever", "year": 2022, "rating": 3.3, "director": "Ryan Coogler"},
    {"title": "Glass Onion", "year": 2022, "rating": 3.4, "director": "Rian Johnson"},
    {"title": "Thor: Love and Thunder", "year": 2022, "rating": 2.4, "director": "Taika Waititi"},
    {"title": "Top Gun: Maverick", "year": 2022, "rating": 4.0, "director": "Joseph Kosinski"},
    {"title": "Doctor Strange in the Multiverse of Madness", "year": 2022, "rating": 2.9, "director": "Sam Raimi"},
    {"title": "RRR", "year": 2022, "rating": 4.2, "director": "S. S. Rajamouli"},
    {"title": "The Batman", "year": 2022, "rating": 4.0, "director": "Matt Reeves"},
    {"title": "Turning Red", "year": 2022, "rating": 3.4, "director": "Domee Shi"},
    {"title": "Spider-Man: No Way Home", "year": 2021, "rating": 3.8, "director": "Jon Watts"},
    {"title": "All Too Well: The Short Film", "year": 2021, "rating": 4.2, "director": "Taylor Swift"},
    {"title": "tick, tick… BOOM!", "year": 2021, "rating": 3.8, "director": "Lin-Manuel Miranda"},
    {"title": "The Black Phone", "year": 2021, "rating": 3.3, "director": "Scott Derrickson"},
    {"title": "Dune", "year": 2021, "rating": 3.9, "director": "Denis Villeneuve"},
    {"title": "Shang-Chi and the Legend of the Ten Rings", "year": 2021, "rating": 3.4, "director": "Destin Daniel Cretton"},
    {"title": "Free Guy", "year": 2021, "rating": 3.0, "director": "Shawn Levy"},
    {"title": "Black Widow", "year": 2021, "rating": 2.9, "director": "Cate Shortland"},
    {"title": "Luca", "year": 2021, "rating": 3.7, "director": "Enrico Casarosa"},
    {"title": "The Suicide Squad", "year": 2021, "rating": 3.5, "director": "James Gunn"},
    {"title": "Soul", "year": 2020, "rating": 3.9, "director": "Pete Docter"},
    {"title": "A Quiet Place Part II", "year": 2020, "rating": 3.4, "director": "John Krasinski"},
    {"title": "Palm Springs", "year": 2020, "rating": 3.8, "director": "Max Barbakow"},
    {"title": "Star Wars: The Rise of Skywalker", "year": 2019, "rating": 2.3, "director": "J. J. Abrams"},
    {"title": "Jumanji: The Next Level", "year": 2019, "rating": 2.9, "director": "Jake Kasdan"},
    {"title": "Frozen 2", "year": 2019, "rating": 3.1, "director": "Chris Buck & Jennifer Lee"},
    {"title": "El Camino: A Breaking Bad Movie", "year": 2019, "rating": 3.6, "director": "Vince Gilligan"},
    {"title": "Just Mercy", "year": 2019, "rating": 3.8, "director": "Destin Daniel Cretton"},
    {"title": "Ford v Ferrari", "year": 2019, "rating": 4.0, "director": "James Mangold"},
    {"title": "Fast & Furious Presents: Hobbs & Shaw", "year": 2019, "rating": 2.7, "director": "David Leitch"},
    {"title": "The Lion King (2019)", "year": 2019, "rating": 2.8, "director": "Jon Favreau"},
    {"title": "Spider-Man: Far From Home", "year": 2019, "rating": 3.4, "director": "Jon Watts"},
    {"title": "Oppenheimer", "year": 2023, "rating": 4.4, "director": "Christopher Nolan"},
    {"title": "Wonka", "year": 2023, "rating": 3.5, "director": "Paul King"},
    {"title": "The Little Mermaid", "year": 2023, "rating": 3.1, "director": "Rob Marshall"},
    {"title": "The Whale", "year": 2022, "rating": 3.9, "director": "Darren Aronofsky"},
    {"title": "Everything Everywhere All at Once", "year": 2022, "rating": 4.3, "director": "Daniel Kwan & Daniel Scheinert"},
    {"title": "The Fabelmans", "year": 2022, "rating": 3.9, "director": "Steven Spielberg"},
    {"title": "Nope", "year": 2022, "rating": 3.5, "director": "Jordan Peele"},
    {"title": "Encanto", "year": 2021, "rating": 3.7, "director": "Jared Bush & Byron Howard"},
    {"title": "The Mitchells vs. the Machines", "year": 2021, "rating": 4.1, "director": "Mike Rianda"},
    {"title": "Cruella", "year": 2021, "rating": 3.5, "director": "Craig Gillespie"},
    {"title": "Eternals", "year": 2021, "rating": 2.9, "director": "Chloé Zhao"},
    {"title": "Joker", "year": 2019, "rating": 4.1, "director": "Todd Phillips"},
    {"title": "1917", "year": 2019, "rating": 4.1, "director": "Sam Mendes"},
    {"title": "Parasite", "year": 2019, "rating": 4.6, "director": "Bong Joon-ho"},
    {"title": "Once Upon a Time in Hollywood", "year": 2019, "rating": 4.0, "director": "Quentin Tarantino"},
    {"title": "Marriage Story", "year": 2019, "rating": 4.0, "director": "Noah Baumbach"},
    {"title": "Jojo Rabbit", "year": 2019, "rating": 4.0, "director": "Taika Waititi"},
    {"title": "Uncut Gems", "year": 2019, "rating": 3.8, "director": "Josh & Benny Safdie"},
    {"title": "Spider-Man: Into the Spider-Verse", "year": 2018, "rating": 4.4, "director": "Peter Ramsey & Rodney Rothman"},
    {"title": "Bohemian Rhapsody", "year": 2018, "rating": 3.8, "director": "Bryan Singer"},
    {"title": "A Star Is Born", "year": 2018, "rating": 4.0, "director": "Bradley Cooper"},
    {"title": "Hereditary", "year": 2018, "rating": 4.0, "director": "Ari Aster"},
    {"title": "Get Out", "year": 2017, "rating": 4.2, "director": "Jordan Peele"},
    {"title": "La La Land", "year": 2016, "rating": 4.3, "director": "Damien Chazelle"},
    {"title": "Avengers: Infinity War", "year": 2018, "rating": 4.3, "director": "Anthony & Joe Russo"},
    {"title": "Avengers: Endgame", "year": 2019, "rating": 4.4, "director": "Anthony & Joe Russo"},  # If you want 2010-2018 only, remove this
    {"title": "Black Panther", "year": 2018, "rating": 3.9, "director": "Ryan Coogler"},
    {"title": "A Quiet Place", "year": 2018, "rating": 3.8, "director": "John Krasinski"},
    {"title": "Incredibles 2", "year": 2018, "rating": 3.7, "director": "Brad Bird"},
    {"title": "Roma", "year": 2018, "rating": 4.1, "director": "Alfonso Cuarón"},
    {"title": "BlacKkKlansman", "year": 2018, "rating": 4.0, "director": "Spike Lee"},
    {"title": "A Star Is Born", "year": 2018, "rating": 4.0, "director": "Bradley Cooper"},
    {"title": "Green Book", "year": 2018, "rating": 3.9, "director": "Peter Farrelly"},
    {"title": "Mission: Impossible – Fallout", "year": 2018, "rating": 4.1, "director": "Christopher McQuarrie"},
    {"title": "Crazy Rich Asians", "year": 2018, "rating": 3.5, "director": "Jon M. Chu"},
    {"title": "Get Out", "year": 2017, "rating": 4.2, "director": "Jordan Peele"},
    {"title": "Blade Runner 2049", "year": 2017, "rating": 4.2, "director": "Denis Villeneuve"},
    {"title": "Dunkirk", "year": 2017, "rating": 4.1, "director": "Christopher Nolan"},
    {"title": "Logan", "year": 2017, "rating": 4.1, "director": "James Mangold"},
    {"title": "Baby Driver", "year": 2017, "rating": 3.9, "director": "Edgar Wright"},
    {"title": "Lady Bird", "year": 2017, "rating": 4.0, "director": "Greta Gerwig"},
    {"title": "Three Billboards Outside Ebbing, Missouri", "year": 2017, "rating": 4.2, "director": "Martin McDonagh"},
    {"title": "Call Me by Your Name", "year": 2017, "rating": 4.0, "director": "Luca Guadagnino"},
    {"title": "Spider-Man: Homecoming", "year": 2017, "rating": 3.7, "director": "Jon Watts"},
    {"title": "Coco", "year": 2017, "rating": 4.2, "director": "Lee Unkrich"},
    {"title": "La La Land", "year": 2016, "rating": 4.3, "director": "Damien Chazelle"},    
    {"title": "Arrival", "year": 2016, "rating": 4.1, "director": "Denis Villeneuve"},
    {"title": "Zootopia", "year": 2016, "rating": 4.1, "director": "Rich Moore & Byron Howard"},
    {"title": "Captain America: Civil War", "year": 2016, "rating": 3.8, "director": "Anthony & Joe Russo"},
    {"title": "Moana", "year": 2016, "rating": 3.8, "director": "Ron Clements & John Musker"},
    {"title": "Rogue One: A Star Wars Story", "year": 2016, "rating": 3.8, "director": "Gareth Edwards"},
    {"title": "Deadpool", "year": 2016, "rating": 3.8, "director": "Tim Miller"},
    {"title": "Hacksaw Ridge", "year": 2016, "rating": 4.1, "director": "Mel Gibson"},
    {"title": "Mad Max: Fury Road", "year": 2015, "rating": 4.2, "director": "George Miller"},
    {"title": "Inside Out", "year": 2015, "rating": 4.3, "director": "Pete Docter"},
    {"title": "Star Wars: The Force Awakens", "year": 2015, "rating": 3.6, "director": "J.J. Abrams"},
    {"title": "The Revenant", "year": 2015, "rating": 4.0, "director": "Alejandro G. Iñárritu"},
    {"title": "The Martian", "year": 2015, "rating": 3.9, "director": "Ridley Scott"},
    {"title": "Avengers: Age of Ultron", "year": 2015, "rating": 3.4, "director": "Joss Whedon"},
    {"title": "Room", "year": 2015, "rating": 4.1, "director": "Lenny Abrahamson"},
    {"title": "Kingsman: The Secret Service", "year": 2015, "rating": 3.7, "director": "Matthew Vaughn"},
    {"title": "Interstellar", "year": 2014, "rating": 4.3, "director": "Christopher Nolan"},
    {"title": "Guardians of the Galaxy", "year": 2014, "rating": 4.0, "director": "James Gunn"},
    {"title": "Whiplash", "year": 2014, "rating": 4.4, "director": "Damien Chazelle"},
    {"title": "The Grand Budapest Hotel", "year": 2014, "rating": 4.1, "director": "Wes Anderson"},
    {"title": "Gone Girl", "year": 2014, "rating": 4.0, "director": "David Fincher"},
    {"title": "Birdman", "year": 2014, "rating": 4.0, "director": "Alejandro G. Iñárritu"},
    {"title": "The Lego Movie", "year": 2014, "rating": 3.8, "director": "Phil Lord & Chris Miller"},
    {"title": "Frozen", "year": 2013, "rating": 3.6, "director": "Chris Buck & Jennifer Lee"},
    {"title": "Gravity", "year": 2013, "rating": 3.8, "director": "Alfonso Cuarón"},
    {"title": "Her", "year": 2013, "rating": 4.1, "director": "Spike Jonze"},
    {"title": "The Wolf of Wall Street", "year": 2013, "rating": 4.1, "director": "Martin Scorsese"},
    {"title": "12 Years a Slave", "year": 2013, "rating": 4.2, "director": "Steve McQueen"},
    {"title": "Iron Man 3", "year": 2013, "rating": 3.4, "director": "Shane Black"},
    {"title": "Skyfall", "year": 2012, "rating": 4.0, "director": "Sam Mendes"},
    {"title": "The Avengers", "year": 2012, "rating": 4.0, "director": "Joss Whedon"},
    {"title": "Django Unchained", "year": 2012, "rating": 4.2, "director": "Quentin Tarantino"},
    {"title": "The Dark Knight Rises", "year": 2012, "rating": 3.9, "director": "Christopher Nolan"},
    {"title": "Life of Pi", "year": 2012, "rating": 4.0, "director": "Ang Lee"},
    {"title": "The Help", "year": 2011, "rating": 3.9, "director": "Tate Taylor"},
    {"title": "Harry Potter and the Deathly Hallows: Part 2", "year": 2011, "rating": 4.1, "director": "David Yates"},
    {"title": "Drive", "year": 2011, "rating": 4.0, "director": "Nicolas Winding Refn"},
    {"title": "Rise of the Planet of the Apes", "year": 2011, "rating": 3.8, "director": "Rupert Wyatt"},
    {"title": "Inception", "year": 2010, "rating": 4.5, "director": "Christopher Nolan"},
    {"title": "Toy Story 3", "year": 2010, "rating": 4.3, "director": "Lee Unkrich"},
    {"title": "The Social Network", "year": 2010, "rating": 4.2, "director": "David Fincher"},
    {"title": "Shutter Island", "year": 2010, "rating": 3.9, "director": "Martin Scorsese"},
    {"title": "How to Train Your Dragon", "year": 2010, "rating": 4.1, "director": "Chris Sanders & Dean DeBlois"},
    {"title": "Avatar", "year": 2009, "rating": 3.7, "director": "James Cameron"},
    {"title": "Inglourious Basterds", "year": 2009, "rating": 4.2, "director": "Quentin Tarantino"},
    {"title": "The Hangover", "year": 2009, "rating": 3.6, "director": "Todd Phillips"},
    {"title": "Up", "year": 2009, "rating": 4.1, "director": "Pete Docter"},
    {"title": "District 9", "year": 2009, "rating": 3.9, "director": "Neill Blomkamp"},
    {"title": "Star Trek", "year": 2009, "rating": 3.7, "director": "J.J. Abrams"},
    {"title": "Zombieland", "year": 2009, "rating": 3.6, "director": "Ruben Fleischer"},
    {"title": "The Blind Side", "year": 2009, "rating": 3.6, "director": "John Lee Hancock"},
    {"title": "Sherlock Holmes", "year": 2009, "rating": 3.5, "director": "Guy Ritchie"},
    {"title": "The Dark Knight", "year": 2008, "rating": 4.4, "director": "Christopher Nolan"},
    {"title": "Iron Man", "year": 2008, "rating": 3.8, "director": "Jon Favreau"},
    {"title": "WALL·E", "year": 2008, "rating": 4.2, "director": "Andrew Stanton"},
    {"title": "The Curious Case of Benjamin Button", "year": 2008, "rating": 3.7, "director": "David Fincher"},
    {"title": "Slumdog Millionaire", "year": 2008, "rating": 4.0, "director": "Danny Boyle"},
    {"title": "Kung Fu Panda", "year": 2008, "rating": 3.8, "director": "Mark Osborne & John Stevenson"},
    {"title": "The Incredible Hulk", "year": 2008, "rating": 3.0, "director": "Louis Leterrier"},
    {"title": "Mamma Mia!", "year": 2008, "rating": 3.2, "director": "Phyllida Lloyd"},
    {"title": "No Country for Old Men", "year": 2007, "rating": 4.1, "director": "Joel & Ethan Coen"},
    {"title": "There Will Be Blood", "year": 2007, "rating": 4.2, "director": "Paul Thomas Anderson"},
    {"title": "Ratatouille", "year": 2007, "rating": 4.1, "director": "Brad Bird"},
    {"title": "Juno", "year": 2007, "rating": 3.8, "director": "Jason Reitman"},
    {"title": "The Bourne Ultimatum", "year": 2007, "rating": 3.9, "director": "Paul Greengrass"},
    {"title": "Into the Wild", "year": 2007, "rating": 3.9, "director": "Sean Penn"},
    {"title": "Enchanted", "year": 2007, "rating": 3.4, "director": "Kevin Lima"},
    {"title": "The Departed", "year": 2006, "rating": 4.3, "director": "Martin Scorsese"},
    {"title": "Casino Royale", "year": 2006, "rating": 4.0, "director": "Martin Campbell"},
    {"title": "Little Miss Sunshine", "year": 2006, "rating": 4.0, "director": "Jonathan Dayton & Valerie Faris"},
    {"title": "Pan's Labyrinth", "year": 2006, "rating": 4.2, "director": "Guillermo del Toro"},
    {"title": "300", "year": 2006, "rating": 3.3, "director": "Zack Snyder"},
    {"title": "The Pursuit of Happyness", "year": 2006, "rating": 3.8, "director": "Gabriele Muccino"},
    {"title": "Batman Begins", "year": 2005, "rating": 4.0, "director": "Christopher Nolan"},
    {"title": "Star Wars: Episode III – Revenge of the Sith", "year": 2005, "rating": 3.6, "director": "George Lucas"},
    {"title": "King Kong", "year": 2005, "rating": 3.6, "director": "Peter Jackson"},
    {"title": "Walk the Line", "year": 2005, "rating": 3.9, "director": "James Mangold"},
    {"title": "V for Vendetta", "year": 2005, "rating": 4.0, "director": "James McTeigue"},
    {"title": "The Chronicles of Narnia: The Lion, the Witch and the Wardrobe", "year": 2005, "rating": 3.5, "director": "Andrew Adamson"},
    {"title": "Eternal Sunshine of the Spotless Mind", "year": 2004, "rating": 4.3, "director": "Michel Gondry"},
    {"title": "The Incredibles", "year": 2004, "rating": 4.0, "director": "Brad Bird"},
    {"title": "Mean Girls", "year": 2004, "rating": 3.7, "director": "Mark Waters"},
    {"title": "Harry Potter and the Prisoner of Azkaban", "year": 2004, "rating": 4.0, "director": "Alfonso Cuarón"},
    {"title": "Spider-Man 2", "year": 2004, "rating": 4.0, "director": "Sam Raimi"},
    {"title": "The Notebook", "year": 2004, "rating": 3.6, "director": "Nick Cassavetes"},
    {"title": "Finding Nemo", "year": 2003, "rating": 4.1, "director": "Andrew Stanton"},
    {"title": "Pirates of the Caribbean: The Curse of the Black Pearl", "year": 2003, "rating": 4.0, "director": "Gore Verbinski"},
    {"title": "Kill Bill: Vol. 1", "year": 2003, "rating": 4.1, "director": "Quentin Tarantino"},
    {"title": "Lost in Translation", "year": 2003, "rating": 4.0, "director": "Sofia Coppola"},
    {"title": "School of Rock", "year": 2003, "rating": 3.8, "director": "Richard Linklater"},
    {"title": "Catch Me If You Can", "year": 2002, "rating": 4.0, "director": "Steven Spielberg"},
    {"title": "Spider-Man", "year": 2002, "rating": 3.7, "director": "Sam Raimi"},
    {"title": "The Lord of the Rings: The Two Towers", "year": 2002, "rating": 4.4, "director": "Peter Jackson"},
    {"title": "Signs", "year": 2002, "rating": 3.4, "director": "M. Night Shyamalan"},
    {"title": "The Lord of the Rings: The Fellowship of the Ring", "year": 2001, "rating": 4.4, "director": "Peter Jackson"},
    {"title": "Monsters, Inc.", "year": 2001, "rating": 4.0, "director": "Pete Docter"},
    {"title": "Donnie Darko", "year": 2001, "rating": 4.0, "director": "Richard Kelly"},
    {"title": "Shrek", "year": 2001, "rating": 3.8, "director": "Andrew Adamson & Vicky Jenson"},
    {"title": "Gladiator", "year": 2000, "rating": 4.0, "director": "Ridley Scott"},
    {"title": "Memento", "year": 2000, "rating": 4.3, "director": "Christopher Nolan"},
    {"title": "X-Men", "year": 2000, "rating": 3.5, "director": "Bryan Singer"},
    {"title": "Cast Away", "year": 2000, "rating": 3.9, "director": "Robert Zemeckis"}
]

# build the dataframe
@st.cache_data
def load_movies():
    df = pd.DataFrame(movies)
    df["poster"] = df["title"].apply(get_poster_url)
    return df

df = load_movies()

# title
st.title("Grantboxd")
st.write("Browse and search, and I might have your favorite movie")


# Filters
st.sidebar.header("Filters")

years = sorted(df["year"].unique())
selected_year = st.sidebar.multiselect("Filter by Year", years)

min_rating = st.sidebar.slider("Minimum Rating", 0.0, 5.0, 0.0, 0.1)

filtered = df.copy()
if selected_year:
    filtered = filtered[filtered["year"].isin(selected_year)]

filtered = filtered[filtered["rating"] >= min_rating]


# search section
search_query = st.text_input("Search for a movie", "")

if search_query:
    filtered = filtered[filtered["title"].str.contains(search_query, case=False, na=False)]

# movie list table
st.subheader("Movie List")
st.dataframe(filtered)

# top movies
st.subheader("Top Movies")
st.table(df.sort_values("rating", ascending=False).head(5))

# st.write(df[df["poster"].isna()][["title"]])

## poster pagination

POSTERS_PER_PAGE = 20

total_movies = len(filtered)
total_pages = max(1, (total_movies - 1) // POSTERS_PER_PAGE + 1)

page = st.sidebar.number_input(
    "Page",
    min_value=1,
    max_value=total_pages,
    value=1,
    step=1
)

start_index = (page - 1) * POSTERS_PER_PAGE
end_index = start_index + POSTERS_PER_PAGE

page_df = filtered.iloc[start_index:end_index]

## posters section

st.subheader("Movie Posters")
cols = st.columns(4)

for i, row in filtered.iterrows():
    with cols[i % 4]:

        poster = row["poster"] or "https://via.placeholder.com/300x450?text=No+Image"

        # clickable image inside an expander
        with st.expander(f"{row['title']} ({row['year']})"):
            st.image(poster, width=200)
            
            details = get_movie_details(row["title"])
            if details:
                if details["tagline"]:
                    st.write(f"***{details['tagline']}***")
                st.write(details["overview"])
                st.write(f"**Genres:** {', '.join(details['genres'])}")
                st.write(f"**Runtime:** {details['runtime']} min")
            else:
                st.write("No additional details found.")

st.write(f"Showing page {page} of {total_pages}")

