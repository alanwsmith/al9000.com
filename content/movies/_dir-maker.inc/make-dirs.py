#!/usr/bin/env python3

# This is the script that built
# out the original directires
# and stub files for the first
# run at the movie list.
#
# Keeping it around to make it easier
# to make new entires if there's
# a bunch of them. (Eventually, might
# make this an elisp thing, but that's
# sometime in the future.
#
# Note that the directories have two
# dashes separating the title and
# the year


import re
from pprint import pprint
from pathlib import Path


# The format for the list is:
#
# TITLE ~ YEAR

raw_list = """
"""

original_raw_list = """
Colors ~ 1988 ~ 3
RoboCop 2 ~ 1990 ~ 2
Ray ~ 2004 ~ 3
Walk the Line ~ 2005 ~ 3
American History X ~ 1998 ~ 4
Fight Club ~ 1999 ~ 4
Primal Fear ~ 1996 ~ 3
Powder ~ 1995 ~ 3
The People vs. Larry Flynt ~ 1996 ~ 3
Rounders ~ 1998 ~ 3
Death to Smoochy ~ 2002 ~ 3
Red Dragon ~ 2002 ~ 3
25th Hour ~ 2002 ~ 4
The Italian Job ~ 2003 ~ 3
The Incredible Hulk ~ 2008 ~ 2
Moonrise Kingdom ~ 2012 ~ 3
The Bourne Legacy ~ 2012 ~ 2
Birdman: or (The Unexpected Virtue of Ignorance) ~ 2014 ~ 4
Alita| Battle Angel ~ 2019 ~ 2
The Rocky Horror Picture Show ~ 1975 ~ 3
Less than Zero ~ 1987 ~ 3
No Way Out ~ 1987 ~ 4
Cool World ~ 1992 ~ 3
Heavy Metal ~ 1981 ~ 3
Kalifornia ~ 1993 ~ 3
True Romance ~ 1993 ~ 4
Legends of the Fall ~ 1994 ~ 3
Seven ~ 1995 ~ 4
Being John Malkovich ~ 1999 ~ 3
Mr. and Mrs. Smith ~ 2005 ~ 3
The Departed ~ 2006 ~ 4
Burn After Reading ~ 2008 ~ 2
Inglourious Basterds ~ 2009 ~ 3
Kick-Ass ~ 2010 ~ 3
The Tree of Life ~ 2011 ~ 4
Kick-Ass 2 ~ 2013 ~ 2
Beetlejuice Beetlejuice ~ 2024 ~ 3
What's Eating Gilbert Grape ~ 1993 ~ 4
The Basketball Diaries ~ 1995 ~ 4
The Quick and the Dead ~ 1995 ~ 3
Basic Instinct ~ 1992 ~ 3
The Man in the Iron Mask ~ 1998 ~ 3
The Aviator ~ 2004 ~ 4
Inception ~ 2010 ~ 2
Django Unchained ~ 2012 ~ 2
Time Bandits ~ 1981 ~ 2
Sin City ~ 2005 ~ 4
Grindhouse ~ 2007 ~ 3
Mississippi Burning ~1988 ~ 3
Life of Brian ~ 1979 ~ 2
Whiplash ~ 2014 ~ 3
The Man with One Red Shoe ~ 1985 ~ 3
Sling Blade ~ 1996 ~ 4
The Last Starfighter ~ 1984 ~ 4
Mortal Kombat ~ 1995 ~3
G.I. Joe| The Movie ~ 1987 ~ 3
G.I. Joe| The Rise of Cobra ~ 2009 ~ 3
G.I. Joe| Retaliation ~ 2013  ~ 2
Singin' in the Rain ~ 1952 ~ 3
The Music Man ~ 1962 ~ 3
Toy Story 2 ~ 1999 ~ 4
Toy Story 3 ~ 2010 ~ 4
The Last Picture Show ~ 1971 ~ 3
Easy Rider ~ 1969 ~ 3
The Apartment ~ 1960 ~ 3
American Graffiti ~ 1973 ~ 3
M*A*S*H ~ 1970 ~ 3
West Side Story ~ 1961 ~ 3
West Side Story ~ 2021 ~ 3
Romeo + Juliet ~ 1996 ~ 3
Romeo and Juliet ~ 1968 ~ 3
Interview with the Vampire ~ 1994 ~ 3
Cube 2| Hypercube ~ 2002 ~ 3
Cube Zero ~ 2004 ~ 3
Tommy ~ 1975 ~ 3
Bottle Rocket ~ 1996 ~ 3
Rushmore ~ 1998 ~ 4
The Royal Tenenbaums ~ 2001 ~ 2
The Life Aquatic with Steve Zissou ~ 2004 ~ 3
Fantastic Mr. Fox ~ 2009 ~ 4
The Grand Budapest Hotel ~ 2014 ~ 3
Isle of Dogs ~ 2018 ~ 3
L.A. Confidential ~ 1997 ~ 4
Three Colors|Red ~ 1994 ~ 3
Three Colors|Blue ~ 1993 ~ 3
Three Colors|White ~ 1994 ~ 3
The Wrestler ~ 2008 ~ 4
Spirited Away ~ 2001 ~ 3
Ninja Scroll ~ 1993 ~ 4
Vampire Hunter D ~ 1985 ~ 4
Zootopia ~ 2016 ~ 3
Inside Out 2 ~ 2024 ~ 4
The Devil's Advocate ~ 1997 ~ 4
The Good, the Bad and the Ugly ~ 1966 ~ 3
A Hard Day's Night ~ 1964 ~ 2
The Pianist ~ 2002 ~ 3
The Gods Must Be Crazy ~1980 ~ 2
Blow ~ 2001 ~ 3
Empire of the Sun ~ 1987 ~ 3
Ran ~ 1985 ~ 3
Scrooged ~ 1988 ~ 4
A Christmas Carol ~ 1984 ~ 4 
Race for Your Life, Charlie Brown ~ 1977 ~ 3
A Fistful of Dollars ~ 1964 ~3
The Iron Giant ~ 1999 ~ 4
Catch Me if You Can ~ 2002 ~ 4
Memento ~ 2000 ~ 3
Glengarry Glen Ross ~ 1992 ~ 4
Star Trek: The Motion Picture ~ 1979 ~ 3
Star Trek II: The Wrath of Khan ~ 1982 ~ 4
Star Trek III: The Search for Spock ~ 1984 ~ 3
Star Trek IV: The Voyage Home ~ 1986 ~ 2
Star Trek V: The Final Frontier ~ 1989 ~ 2
Star Trek VI: The Undiscovered Country ~ 1991 ~ 2
Star Trek Generations ~ 1994 ~ 3
Star Trek| First Contact ~ 1996 ~ 3
Star Trek| Insurrection ~ 1998 ~ 3
Star Trek| Nemesis ~ 2002 ~ 3
Star Trek ~ 2009 ~ 4
Star Trek Into Darkness ~ 2013 ~ 3
Star Trek Beyond ~ 2016 ~ 2
The Saint ~ 1997 ~ 4
Back to the Future ~ 1985 ~ 4
Back to the Future Part II ~ 1989 ~ 3
Back to the Future Part III ~ 1990 ~ 2
Independence Day ~ 1996 ~ 4
Good Will Hunting ~ 1997 ~ 4
Casablanca ~ 1942 ~ 4
Rogue One: A Star Wars Story ~ 2016 ~ 4
Star Wars ~ 1977 ~ 4
V for Vendetta ~ 2005 ~ 4
Thunderbolts ~ 2025 ~ 3
The Fifth Element ~ 1997 ~ 4
Pulp Fiction ~ 1994 ~ 4
Blade Runner ~ 1982 ~ 4
RoboCop ~ 1987 ~ 4
Judge Dredd ~ 1995 ~ 3
Dredd ~ 2012 ~ 4
The Empire Strikes Back ~ 1980 ~ 4
Return of the Jedi ~1983 ~ 4
Project Hail Mary ~ 2026  ~ 4
Everything Everywhere All at Once ~ 2022  ~ 4
Rocky ~ 1976  ~ 3
Robin Hood: Prince of Thieves ~ 1991  ~ 3
Spider-Man~2002  ~ 3
Spider-Man 2~2004 ~ 3
Spider-Man 3~2007  ~ 3
Spider-Man - Homecoming~2017  ~ 3
Spider-Man - Into the Spider-Verse~2018  ~ 4
Spider-Man - Far From Home~2019  ~ 3
Spider-Man - No Way Home~2021  ~ 3
Spider-Man - Across the Spider-Verse~2023  ~ 4
Spider-Man - Brand New Day~2026  ~ 4
Die Hard ~ 1988 ~ 4
Close Encounters of the Third Kind ~ 1977  ~ 3
The Thing ~ 1982  ~ 4
Creepshow ~ 1982  ~ 3
The Terminator ~ 1984  ~ 3
Terminator 2: Judgment Day ~ 1991 ~ 4
Alien ~ 1979 ~ 3
Aliens ~ 1986 ~ 4
Cast Away ~ 2000 ~ 4
My Cousin Vinny ~ 1992 ~ 3
Fargo ~ 1996 ~ 2
Superman ~ 1978 ~ 4
The Great Escape ~ 1963 ~ 3
The Blues Brothers ~ 1980  ~ 3
The Hunt for Red October ~ 1990  ~ 4
The Shawshank Redemption ~ 1994  ~ 4
Gangs of New York ~ 2002 ~ 4 
Last Action Hero ~ 1993  ~ 3
They Live ~ 1988  ~ 4
Enemy Mine ~ 1985  ~ 4
Heat ~ 1995 ~ 3
The Silence of the Lambs ~ 1991  ~ 4
X-Men ~ 2000 ~ 3
Deadpool ~ 2016 ~ 4
Ferris Bueller's Day Off ~ 1986  ~ 4
The Breakfast Club ~ 1985  ~ 4
Weird Science ~ 1985 ~ 3 
Runaway ~ 1984 ~ 3
Total Recall ~ 1990 ~ 4
The Running Man ~ 1987 ~ 3
Poltergeist ~ 1982 ~ 4
A Nightmare on Elm Street ~ 1984 ~ 4
Shrek ~ 2001  ~ 4
Toy Story ~ 1995  ~ 4
Inside Out ~ 2015  ~ 4
Up ~ 2009  ~ 4
Cars ~ 2006 ~ 3
A Bug's Life ~ 1998  ~ 3
Antz ~ 1998  ~ 3
WALL-E ~ 2008 ~ 4 
The Little Mermaid ~ 1989  ~ 3
Aladdin ~ 1992  ~ 4
Beauty and the Beast ~ 1991  ~ 3
Fantasia ~ 1940  ~ 3
Donnie Darko ~ 2001 ~ 3
Pacific Rim ~ 2013  ~ 2
Revenge of the Nerds ~ 1984  ~ 3
Braveheart ~ 1995  ~ 3
How to Train Your Dragon ~ 2010  ~ 3
Pink Floyd: The Wall ~ 1982  ~ 3
Dune ~ 1984  ~ 3
Ladyhawke ~ 1985  ~ 3
WarGames ~ 1983  ~ 4
Spies Like Us ~ 1985  ~ 3
Speed Racer ~ 2008 ~ 4 
The Matrix ~ 1999  ~ 4
Leon: The Professional ~ 1994  ~ 4
Romancing the Stone ~ 1984  ~ 4
The Game ~ 1997 ~ 4 
Watchmen ~ 2009  ~ 4
Green Lantern ~ 2011 ~ 2
Better Off Dead ~ 1985 ~ 3
Flash Gordon ~ 1980  ~ 4
Beverly Hills Cop ~ 1984  ~ 4
Dr. Strangelove: or| How I Learned to Stop Worrying and Love the Bomb ~ 1964  ~ 3
Reservoir Dogs ~ 1992 ~ 4 
Kill Bill| Vol. 1 ~ 2003  ~ 4
Kill Bill| Vol. 2 ~ 2004 ~ 4 
The Usual Suspects ~ 1995 ~ 4 
E.T.: the Extra-Terrestrial ~ 1982  ~ 4
2001: A Space Odyssey ~ 1968 ~ 3 
2010: The Year We Make Contact ~ 1984  ~ 3
To Kill a Mockingbird ~ 1962  ~ 4
Mr. Smith Goes to Washington ~ 1939  ~ 4
Saving Private Ryan ~ 1998  ~ 4
Apollo 13 ~ 1995 ~ 4 
Hoosiers ~ 1986  ~ 3
The Bridge on the River Kwai ~ 1957  ~ 3
The Miracle Worker ~ 1962  ~ 3
One Flew Over the Cuckoo's Nest ~ 1975  ~ 4
The Shining ~ 1980 ~ 3
The Diary of Anne Frank ~ 1959  ~ 3
The Right Stuff ~ 1983  ~ 3
Philadelphia ~ 1993 ~ 3 
The Wizard of Oz ~ 1939 ~ 3
High Noon ~ 1952 ~ 3 
Field of Dreams ~ 1989  ~ 3
Seven Samurai ~ 1954 ~ 3 
Ghost in the Shell ~ 1995 ~ 4
Lawrence of Arabia ~ 1962  ~ 2
Glory ~ 1989 ~ 4 
Dark City ~ 1998  ~ 4
The City of Lost Children ~ 1995  ~ 4
All the President's Men ~ 1976 ~ 3 
Dave ~ 1993 ~ 4 
Forrest Gump ~ 1994  ~ 4
Pinocchio ~ 1940 ~ 3 
Bambi ~ 1942 ~ 3 
The Sound of Music ~ 1965  ~ 3
12 Angry Men ~ 1957 ~ 4 
Spartacus ~ 1960 ~ 3 
Seabiscuit ~ 2003 ~ 4 
Dead Poets Society ~ 1989  ~ 4
Rudy ~ 1993 ~ 3 
October Sky ~ 1999  ~ 4
Ben-Hur ~ 1959 ~ 3 
Dances with Wolves ~ 1990  ~ 3
Rain Man ~ 1988 ~ 3 
Cool Hand Luke ~ 1967  ~ 3
Fast Times at Ridgemont High ~ 1982  ~ 3
Dazed and Confused ~ 1993 ~ 4 
Erin Brockovich ~ 2000 ~ 3 
Thelma & Louise ~ 1991 ~ 3 
Fiddler on the Roof ~ 1971  ~ 3
Stand and Deliver ~ 1988 ~ 4
Stand by Me ~ 1986 ~ 3 
Pretty Woman ~ 1990  ~ 3
The Thomas Crown Affair ~ 1968  ~ 4
Harold and Maude ~ 1971  ~ 4
The Graduate ~ 1967 ~ 4 
A Beautiful Mind ~ 2001  ~ 4
The Karate Kid ~ 1984 ~ 4 
Wicked ~ 2024 ~ 4 
Snow White and the Seven Dwarfs ~ 1937  ~ 3
The Lion King ~ 1994 ~ 4 
Cinderella ~ 1950 ~ 3 
Finding Nemo ~ 2003 ~ 4 
When Harry Met Sally ~ 1989 ~ 3
Sleepless in Seattle ~ 1993  ~ 2
Edge of Tomorrow ~ 2014 ~ 4 
Looper ~ 2012 ~ 4 
Unforgiven ~ 1992  ~ 3
Primer ~ 2004 ~ 4
Butch Cassidy and the Sundance Kid ~ 1969   ~ 3
Crouching Tiger, Hidden Dragon ~ 2000 ~ 4 
Raging Bull ~ 1980 ~ 3 
Bull Durham ~ 1988 ~ 3 
Major League ~ 1989 ~ 3 
Spaceballs ~ 1987 ~ 4 
The Hustler ~ 1961 ~  3
Caddyshack ~ 1980 ~ 3 
Fletch ~ 1985  ~ 3
Jerry Maguire ~ 1996  ~ 3
Vertigo ~ 1958 ~ 3 
Chinatown ~ 1974  ~ 4
Rear Window ~ 1954 ~ 3 
The Third Man ~ 1949  ~ 3
The Maltese Falcon ~ 1941  ~ 4
North by Northwest ~ 1959  ~ 3
Blue Velvet ~ 1986 ~ 4 
The Hunger Games ~ 2012 ~ 3
King Kong ~ 1933 ~ 3
Ready Player One ~ 2018  ~ 4
Miracle on 34th Street ~ 1947  ~ 3
Groundhog Day ~ 1993  ~ 4
Beetlejuice ~ 1988 ~ 4 
Big ~ 1988 ~ 3 
A Clockwork Orange ~ 1971  ~ 3
Invasion of the Body Snatchers ~ 1956  ~ 3
War of the Worlds ~ 2005 ~  2
The Godfather ~ 1972 ~ 3
Goodfellas ~ 1990  ~ 4
Bonnie and Clyde ~ 1967  ~ 3
O Brother, Where Art Thou? ~ 2000  ~ 3
Scarface ~ 1983 ~ 3 
The Conversation ~ 1974  ~ 4
A Few Good Men ~ 1992 ~ 4 
Titanic ~ 1997 ~ 4 
The Ten Commandments ~ 1956  ~ 3
Dirty Dancing ~ 1987 ~ 3 
Ratatouille ~ 2007 ~ 3 
Armageddon ~ 1998 ~ 3 
Deep Impact ~ 1998  ~ 3
The Abyss ~ 1989 ~ 4 
Wall Street ~ 1987 ~ 3 
Taxi Driver ~ 1976 ~ 3 
Apocalypse Now ~ 1979  ~ 4
Citizen Kane ~ 1941 ~ 3 
Network ~ 1976 ~ 4 
Sunset Boulevard ~ 1950  ~ 3
Drugstore Cowboy ~ 1989 ~ 3 
Jaws ~ 1975 ~ 3 
The Treasure of the Sierra Madre ~ 1948  ~ 3
The Sixth Sense ~ 1999 ~ 4 
A Streetcar Named Desire ~ 1951  ~ 3
Some Like It Hot ~ 1959 ~ 3 
Dracula ~ 1992  ~ 4
John Wick ~ 2014 ~ 4 
Top Gun ~ 1986  ~ 4
Dirty Harry ~ 1971  ~ 3
Animal House ~ 1978  ~ 3
Porky's ~ 1981 ~ 3 
A League of Their Own ~ 1992  ~ 3
Psycho ~ 1960 ~ 3 
Planet of the Apes ~ 1968  ~ 3
Logan's Run ~ 1976 ~ 4 
Airplane! ~ 1980 ~ 3 
Vacation ~ 1983 ~ 3 
Moon ~ 2009 ~ 4 
Galaxy Quest ~ 1999  ~ 4
Tropic Thunder ~ 2008  ~ 4
The Exorcist ~ 1973 ~ 3 
The Birds ~ 1963 ~ 3 
The French Connection ~ 1971  ~ 3
Indiana Jones and the Temple of Doom ~ 1984 ~ 3
Indiana Jones and the Last Crusade ~ 1989 ~ 2
Raiders of the Lost Ark ~ 1981 ~ 4 
Deliverance ~ 1972 ~ 3 
The Manchurian Candidate ~ 1962  ~ 4
Fatal Attraction ~ 1987 ~ 3 
The Deer Hunter ~ 1978 ~ 3 
The Fugitive ~ 1993 ~ 4 
Jurassic Park ~ 1993 ~ 4 
Bullitt ~ 1968 ~ 3 
Tron ~ 1982 ~ 4 
The Black Hole ~ 1979  ~ 4
Marathon Man ~ 1976 ~ 3 
Speed ~ 1994  ~ 3
Full Metal Jacket ~ 1987  ~ 4
The China Syndrome ~ 1979  ~ 3
The Andromeda Strain ~ 1971  ~ 3
The Guns of Navarone ~ 1961 ~ 3 
The Omen ~ 1976 ~ 3 
The Magnificent Seven ~ 1960  ~ 3
Platoon ~ 1986 ~ 3
The Thin Red Line ~ 1998  ~ 3
Halloween ~ 1978 ~ 4 
Witchboard ~ 1986 ~ 4 
The Dirty Dozen ~ 1967  ~ 3
Jojo Rabbit ~ 2019 ~ 4 
Cape Fear ~ 1991 ~ 2
Cube ~ 1997  ~ 4
The Wolf of Wall Street ~ 2013  ~ 4
Amsterdam ~ 2022 ~ 3 
Gladiator ~ 2000  ~ 3
The Insider ~ 1999 ~ 3
Wag the Dog ~ 1997 ~ 4
Hancock ~ 2008  ~ 3
Real Genius ~ 1985  ~ 4
Wayne's World ~ 1992 ~ 3 
The Martian ~ 2015 ~ 4
Ghostbusters ~ 1984 ~ 4
Ghostbusters II ~ 1989 ~ 3
Ghostbusters ~ 2016 ~ 3
Zoolander ~ 2001 ~ 4
Once Upon a Time in Hollywood ~ 2019 ~ 4
The Sandlot ~ 1993 ~ 3
Pet Sematary ~ 1989 ~ 3
Three Amigos ~ 1986 ~ 4
Scott Pilgrim vs. the World ~ 2010 ~ 4
Top Secret! ~ 1984 ~ 3
The Naked Gun: From the Files of Police Squad! ~ 1988 ~ 3
Dogma ~ 1999 ~ 4
Starship Troopers ~ 1997 ~ 4
Labyrinth ~ 1986 ~ 4
Legend ~ 1985 ~ 4
UHF ~ 1989 ~ 2
Grosse Pointe Blank ~ 1997 ~ 3
High Fidelity ~ 2000 ~ 4
The NeverEnding Story ~ 1984 ~ 3
The 40-Year-Old Virgin ~ 2005 ~ 3
Idiocracy ~ 2006 ~ 4
Get Out ~ 2017 ~ 4
Monty Python and the Holy Grail ~ 1975 ~ 3
Brazil ~ 1985 ~ 3
12 Monkeys ~ 1995  ~ 4
Men in Black ~ 1997 ~ 4
Men in Black II ~ 2002 ~ 3
Men in Black 3 ~ 2012 ~ 3
Raising Arizona ~ 1987 ~ 3
The Hudsucker Proxy ~ 1994 ~ 4
Hot Fuzz ~ 2007 ~ 4
Hackers ~ 1995 ~ 4
The Prestige ~ 2006 ~ 4
The Illusionist ~ 2006  ~ 3
Mission Impossible ~ 1996 ~ 4
Mission Impossible 2 ~ 2000 ~ 3
Blade II ~ 2002 ~ 3
Blade ~ 1998 ~ 4
Police Academy ~ 1984 ~ 4
Police Academy 2: Their First Assignment ~ 1985 ~ 3
Police Academy 3: Back in Training ~ 1986 ~ 3
Police Academy 4: Citizens on Patrol ~ 1987 ~ 3
The Rock ~ 1996 ~ 3
Con Air ~ 1997 ~ 3 
The Truman Show ~ 1998 ~ 4
EDtv ~ 1999 ~ 3
Ace Ventura: Pet Detective ~ 1994 ~ 3
Eternal Sunshine of the Spotless Mind ~ 2004 ~ 4
The Day After Tomorrow ~ 2004 ~ 3
Monsters, Inc. ~ 2001 ~ 4
Rush Hour ~ 1998 ~ 3
Bad Boys ~ 1995 ~ 3
Anchorman: The Legend of Ron Burgundy ~ 2004 ~ 4
Happy Gilmore ~ 1996 ~ 3
Lock, Stock and Two Smoking Barrels ~ 1998 ~ 2
Pi ~ 1998 ~ 4
Snatch ~ 2000 ~ 4
Coming to America ~ 1988 ~ 3
Clue ~ 1985 ~ 4
Snowpiercer ~ 2013 ~ 3
Sicario ~ 2015  ~ 3
Napoleon Dynamite ~ 2004 ~ 3
The Lego Movie ~ 2014  ~ 4
Dodgeball: A True Underdog Story ~ 2004 ~ 2
Air Force One ~ 1997 ~ 3
Fear and Loathing in Las Vegas ~ 1998 ~ 4
Ocean's Eleven ~ 2001 ~ 4
Ocean's Twelve ~ 2004 ~ 3 
Ocean's Thirteen ~ 2007 ~ 2
The Princess Bride ~ 1987 ~ 4
Boyz n the Hood ~ 1991  ~ 3
Training Day ~ 2001 ~ 3
The Adventures of Buckaroo Banzai: Across the 8th Dimension ~ 1984 ~ 3
The Ice Pirates ~ 1984 ~ 4
Pitch Perfect ~ 2012  ~ 4
Interstellar ~ 2014 ~ 4
The Blood of Heroes ~ 1989  ~ 4
Rise of the Planet of the Apes ~ 2011 ~ 3
The Pelican Brief ~ 1993 ~ 3
Ricochet ~ 1991 ~ 4
Harry and the Hendersons ~ 1987 ~ 3
The Manhattan Project ~ 1986 ~ 3
Footloose ~ 1984 ~ 3
Twilight Zone: The Movie ~ 1983 ~ 4
All That Jazz ~ 1979 ~ 3
The Incredibles ~ 2004  ~ 4
Contact ~ 1997 ~ 4
Hero ~ 2002 ~ 4 
Big Trouble in Little China ~ 1986 ~ 4
Furiosa: A Mad Max Saga ~ 2024 ~ 2
Coraline ~ 2009 ~ 3
Das Boot ~ 1981  ~ 3
Talladega Nights: The Ballad of Ricky Bobby ~ 2006 ~ 3
Gremlins ~ 1984 ~ 3
Gremlins 2: The New Batch ~ 1990 ~ 2
Amadeus ~ 1984 ~ 3
The Hangover ~ 2009 ~ 3
South Park: Bigger, Longer & Uncut ~ 1999 ~ 4
Quills ~ 2000 ~ 4
Synecdoche, New York ~ 2008 ~ 4
Team America: World Police ~ 2004 ~ 2
Mad Max ~ 1979 ~ 2
Mad Max 2: The Road Warrior ~ 1981 ~ 3
Lethal Weapon ~ 1987 ~ 4
Lethal Weapon 2 ~ 1989 ~ 3
Mad Max Beyond Thunderdome ~ 1985 ~ 3
Mad Max - Fury Road ~ 2015 ~ 4
The Bourne Identity ~ 2002 ~ 4
Meet the Parents ~ 2000 ~ 2
Scary Movie ~ 2000 ~ 3
Event Horizon ~ 1997 ~ 4
Predator ~ 1987 ~ 4
A Scanner Darkly ~ 2006 ~ 3
28 Days Later ~ 2002 ~ 3
Zack and Miri Make a Porno ~ 2008 ~ 2
American Beauty ~ 1999 ~ 4
The Mask ~ 1994 ~ 4
Dumb and Dumber ~ 1994 ~ 2
There's Something About Mary ~ 1998 ~ 2
One Hour Photo ~ 2002  ~ 3
Step Brothers ~ 2008 ~ 2
Unbreakable ~ 2000 ~ 2
Glass ~ 2019 ~ 2
In the Line of Fire ~ 1993 ~ 4
Charlie and the Chocolate Factory ~ 1964 ~ 3
The Nightmare Before Christmas ~ 1993 ~ 4
Dangerous Minds ~ 1995 ~ 3
"""

class Movie():
    def __init__(self, title, year, stars):
        self._title = title.strip()
        self._year = int(year.strip())
        self._stars = stars.strip()

    def title(self):
        return self._title

    def year(self):
        return self._year

    def stars(self):
        return self._stars

    def dir(self):
        return f"""{re.sub(r"[^A-Za-z0-9]+", "-",
                      re.sub(r"!|'|\.", "", self.title().strip().split(":")[0].lower()))}--{self.year()}"""

                      

def get_movies():
    items = raw_list.splitlines()
    movies = []
    for item in items:
        print(item)
        parts = item.split("~")
        if len(parts) > 1:
            movies.append(Movie(parts[0], parts[1], parts[2]))
    return sorted(movies, key=lambda movie: movie.dir())
        

def make_dirs(movies):
    for movie in movies:
        Path(f"""output/{movie.dir()}""").mkdir(
            exist_ok=True
        )

def make_files(movies):
    for movie in movies:
        file = Path(f"""output/{movie.dir()}/index.html""")
        with open(file, "w") as _out:
            _out.write(f"""== extends "/templates.inc/switches/movie.html"

== block toml
title = "{movie.title()} ({movie.year()})"
status = "draft"
stars = "{movie.stars()}"
== endblock 

== block content 
== filter md

TKTKTK

== endfilter
== endblock
""")




if __name__ == "__main__":
    movies = get_movies()
    make_dirs(movies)
    make_files(movies)

