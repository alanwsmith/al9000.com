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
Star Trek: The Motion Picture ~ 1979
Star Trek II: The Wrath of Khan ~ 1982
Star Trek III: The Search for Spock ~ 1984
Star Trek IV: The Voyage Home ~ 1986
Star Trek V: The Final Frontier ~ 1989
Star Trek VI: The Undiscovered Country ~ 1991
Star Trek Generations ~ 1994
Star Trek| First Contact ~ 1996
Star Trek| Insurrection ~ 1998
Star Trek| Nemesis ~ 2002
Star Trek ~ 2009
Star Trek Into Darkness ~ 2013
Star Trek Beyond ~ 2016
The Saint ~ 1997  
Back to the Future ~ 1985  
Back to the Future Part II ~ 1989
Back to the Future Part III ~ 1990
Independence Day ~ 1996  
Good Will Hunting ~ 1997  
Casablanca ~ 1942  
Rogue One: A Star Wars Story ~ 2016  
Star Wars ~ 1977  
V for Vendetta ~ 2005  
Thunderbolts ~ 2025  
The Fifth Element ~ 1997  
Pulp Fiction ~ 1994  
Blade Runner ~ 1982  
RoboCop ~ 1987  
The Empire Strikes Back~ 1980
Project Hail Mary ~ 2026  
Everything Everywhere All at Once ~ 2022  
Rocky ~ 1976  
Robin Hood: Prince of Thieves ~ 1991  
Spider-Man~2002  
Spider-Man 2~2004  
Spider-Man 3~2007  
The Amazing Spider-Man~2012  
The Amazing Spider-Man 2~2014  
Spider-Man - Homecoming~2017  
Spider-Man - Into the Spider-Verse~2018  
Spider-Man - Far From Home~2019  
Spider-Man - No Way Home~2021  
Spider-Man - Across the Spider-Verse~2023  
Spider-Man - Brand New Day~2026 
Die Hard ~ 1988  
Close Encounters of the Third Kind ~ 1977  
The Thing ~ 1982  
Creepshow ~ 1982  
The Terminator ~ 1984  
Alien ~ 1979  
Cast Away ~ 2000  
My Cousin Vinny ~ 1992  
Fargo ~ 1996  
Superman ~ 1978  
Dr. No ~ 1962  
The Great Escape ~ 1963  
The Blues Brothers ~ 1980  
The Hunt for Red October ~ 1990  
The Shawshank Redemption ~ 1994  
Gangs of New York ~ 2002  
Last Action Hero ~ 1993  
They Live ~ 1988  
Enemy Mine ~ 1985  
Marvel Cinematic Universe ~ 2008  
Heat ~ 1995  
The Silence of the Lambs ~ 1991  
X-Men ~ 2000  
Deadpool ~ 2016  
Ferris Bueller's Day Off ~ 1986  
The Breakfast Club ~ 1985  
Weird Science ~ 1985  
Runaway ~ 1984  
Poltergeist ~ 1982  
A Nightmare on Elm Street ~ 1984  
Shrek ~ 2001  
Toy Story ~ 1995  
Inside Out ~ 2015  
Up ~ 2009  
Cars ~ 2006  
A Bug's Life ~ 1998  
Antz ~ 1998  
WALL-E ~ 2008  
The Little Mermaid ~ 1989  
Aladdin ~ 1992  
Beauty and the Beast ~ 1991  
Fantasia ~ 1940  
Donnie Darko ~ 2001  
Pacific Rim ~ 2013  
Revenge of the Nerds ~ 1984  
Braveheart ~ 1995  
How to Train Your Dragon ~ 2010  
Pink Floyd: The Wall ~ 1982  
Dune ~ 1984  
Ladyhawke ~ 1985  
WarGames ~ 1983  
Spies Like Us ~ 1985  
Speed Racer ~ 2008  
The Matrix ~ 1999  
Leon: The Professional ~ 1994  
Romancing the Stone ~ 1984  
The Game ~ 1997  
Watchmen ~ 2009  
Green Lantern ~ 2011  
Better Off Dead... ~ 1985  
Flash Gordon ~ 1980  
Beverly Hills Cop ~ 1984  
Dr. Strangelove: or| How I Learned to Stop Worrying and Love the Bomb ~ 1964  
Reservoir Dogs ~ 1992  
Kill Bill| Vol. 1 ~ 2003  
Kill Bill| Vol. 2 ~ 2004  
The Usual Suspects ~ 1995  
E.T.: the Extra-Terrestrial ~ 1982  
2001: A Space Odyssey ~ 1968  
2010: The Year We Make Contact ~ 1984  
To Kill a Mockingbird ~ 1962  
Mr. Smith Goes to Washington ~ 1939  
Saving Private Ryan ~ 1998  
Apollo 13 ~ 1995  
Hoosiers ~ 1986  
The Bridge on the River Kwai ~ 1957  
The Miracle Worker ~ 1962  
One Flew Over the Cuckoo's Nest ~ 1975  
The Shining ~ 1980  
The Diary of Anne Frank ~ 1959  
The Right Stuff ~ 1983  
Philadelphia ~ 1993  
The Wizard of Oz ~ 1939  
High Noon ~ 1952  
Field of Dreams ~ 1989  
Seven Samurai ~ 1954  
Ghost in the Shell ~ 1995  
Lawrence of Arabia ~ 1962  
Glory ~ 1989  
Dark City ~ 1998  
The City of Lost Children ~ 1995  
All the President's Men ~ 1976  
Dave ~ 1993  
Forrest Gump ~ 1994  
Pinocchio ~ 1940  
Bambi ~ 1942  
The Sound of Music ~ 1965  
12 Angry Men ~ 1957  
Spartacus ~ 1960  
Seabiscuit ~ 2003  
Dead Poets Society ~ 1989  
Rudy ~ 1993  
October Sky ~ 1999  
Ben-Hur ~ 1959  
Dances with Wolves ~ 1990  
Rain Man ~ 1988  
Cool Hand Luke ~ 1967  
Fast Times at Ridgemont High ~ 1982  
Dazed and Confused ~ 1993  
Erin Brockovich ~ 2000  
Thelma & Louise ~ 1991  
Fiddler on the Roof ~ 1971  
Stand and Deliver ~ 1988  
Stand by Me ~ 1986  
Pretty Woman ~ 1990  
The Thomas Crown Affair ~ 1968  
Harold and Maude ~ 1971  
The Graduate ~ 1967  
A Beautiful Mind ~ 2001  
The Karate Kid ~ 1984  
Wicked ~ 2024  
Snow White and the Seven Dwarfs ~ 1937  
The Lion King ~ 1994  
Cinderella ~ 1950  
Finding Nemo ~ 2003  
When Harry Met Sally... ~ 1989  
Sleepless in Seattle ~ 1993  
Edge of Tomorrow ~ 2014  
Looper ~ 2012  
Unforgiven ~ 1992  
Butch Cassidy and the Sundance Kid ~ 1969  
Crouching Tiger, Hidden Dragon ~ 2000  
Raging Bull ~ 1980  
Bull Durham ~ 1988  
Major League ~ 1989  
Spaceballs ~ 1987  
The Hustler ~ 1961  
Caddyshack ~ 1980  
Fletch ~ 1985  
Jerry Maguire ~ 1996  
Vertigo ~ 1958  
Chinatown ~ 1974  
Rear Window ~ 1954  
The Third Man ~ 1949  
The Maltese Falcon ~ 1941  
North by Northwest ~ 1959  
Blue Velvet ~ 1986  
The Lord of the Rings: The Fellowship of the Ring ~ 2001  
The Hunger Games ~ 2012  
King Kong ~ 1933  
Ready Player One ~ 2018  
Miracle on 34th Street ~ 1947  
Groundhog Day ~ 1993  
Beetlejuice ~ 1988  
Big ~ 1988  
A Clockwork Orange ~ 1971  
Invasion of the Body Snatchers ~ 1956  
The War of the Worlds ~ 1953  
The Godfather ~ 1972  
Goodfellas ~ 1990  
Bonnie and Clyde ~ 1967  
O Brother, Where Art Thou? ~ 2000  
Scarface ~ 1983  
The Conversation ~ 1974  
A Few Good Men ~ 1992  
Titanic ~ 1997  
The Ten Commandments ~ 1956  
Dirty Dancing ~ 1987  
Ratatouille ~ 2007  
Armageddon ~ 1998  
Deep Impact ~ 1998  
The Abyss ~ 1989  
Wall Street ~ 1987  
Taxi Driver ~ 1976  
Apocalypse Now ~ 1979  
Citizen Kane ~ 1941  
Network ~ 1976  
Sunset Boulevard ~ 1950  
Drugstore Cowboy ~ 1989  
Jaws ~ 1975  
The Treasure of the Sierra Madre ~ 1948  
The Sixth Sense ~ 1999  
A Streetcar Named Desire ~ 1951  
Some Like It Hot ~ 1959  
Dracula ~ 1931  
John Wick ~ 2014  
Top Gun ~ 1986  
Dirty Harry ~ 1971  
Animal House ~ 1978  
Porky's ~ 1981  
A League of Their Own ~ 1992  
Psycho ~ 1960  
Planet of the Apes ~ 1968  
Logan's Run ~ 1976  
Airplane! ~ 1980  
Vacation ~ 1983  
Moon ~ 2009  
Galaxy Quest ~ 1999  
Tropic Thunder ~ 2008  
The Exorcist ~ 1973  
The Birds ~ 1963  
The French Connection ~ 1971  
Indiana Jones and the Temple of Doom ~ 1984
Indiana Jones and the Last Crusade ~ 1989
Raiders of the Lost Ark ~ 1981  
Deliverance ~ 1972  
The Manchurian Candidate ~ 1962  
Fatal Attraction ~ 1987  
The Deer Hunter ~ 1978  
The Fugitive ~ 1993  
Jurassic Park ~ 1993  
Bullitt ~ 1968  
The Mechanic ~ 1972  
Tron ~ 1982  
The Black Hole ~ 1979  
Marathon Man ~ 1976  
Speed ~ 1994  
Full Metal Jacket ~ 1987  
The China Syndrome ~ 1979  
The Andromeda Strain ~ 1971  
The Guns of Navarone ~ 1961  
The Omen ~ 1976  
The Magnificent Seven ~ 1960  
Platoon ~ 1986  
The Thin Red Line ~ 1998  
Halloween ~ 1978  
Witchboard ~ 1986  
The Dirty Dozen ~ 1967  
Jojo Rabbit ~ 2019  
Cape Fear ~ 1962  
Cube ~ 1997  
Training Day ~ 2001  
The Wolf of Wall Street ~ 2013  
Amsterdam ~ 2022  
Gladiator ~ 2000  
The Insider ~ 1999  
Hancock ~ 2008  
Real Genius ~ 1985  
Wayne's World ~ 1992  
The Martian ~ 2015
Ghostbusters ~ 1984
Ghostbusters II ~ 1989
Ghostbusters ~ 2016
Zoolander ~ 2001
Once Upon a Time in Hollywood ~ 2019
The Sandlot ~ 1993
Pet Sematary ~ 1989
Three Amigos ~ 1986
Scott Pilgrim vs. the World ~ 2010
Top Secret! ~ 1984
The Naked Gun: From the Files of Police Squad! ~ 1988
Dogma ~ 1999
Starship Troopers ~ 1997
Labyrinth ~ 1986
Legend ~ 1985
UHF ~ 1989
Grosse Pointe Blank ~ 1997
High Fidelity ~ 2000
The NeverEnding Story ~ 1984
The Dark Crystal ~ 1982
The 40-Year-Old Virgin ~ 2005
Idiocracy ~ 2006
Get Out ~ 2017
Monty Python and the Holy Grail ~ 1975
Brazil ~ 1985
12 Monkeys ~ 1995 
Men in Black ~ 1997
Men in Black II ~ 2002
Men in Black 3 ~ 2012
Raising Arizona ~ 1987
The Hudsucker Proxy ~ 1994
Hot Fuzz ~ 2007
Hackers ~ 1995
The Prestige ~ 2006
The Illusionist ~ 2006 
Mission Impossible ~ 1996
Mission Impossible 2 ~ 2000
Blade II ~ 2002
Blade ~ 1998
Blade is a 1998
Police Academy ~ 1984
Police Academy 2: Their First Assignment ~ 1985
Police Academy 3: Back in Training ~ 1986
Police Academy 4: Citizens on Patrol ~ 1987
The Rock ~ 1996
Con Air ~ 1997
The Truman Show ~ 1998 
EDtv ~ 1999
Ace Ventura: Pet Detective ~ 1994
Eternal Sunshine of the Spotless Mind ~ 2004
The Day After Tomorrow ~ 2004
Monsters, Inc. ~ 2001
Rush Hour ~ 1998 
Bad Boys ~ 1995
Anchorman: The Legend of Ron Burgundy ~ 2004
Happy Gilmore ~ 1996
Lock, Stock and Two Smoking Barrels ~ 1998 
Pi ~ 1998
Snatch ~ 2000 
Coming to America ~ 1988
Clue ~ 1985
Snowpiercer ~ 2013
Sicario ~ 2015 
Napoleon Dynamite ~ 2004
The Lego Movie ~ 2014 
Dodgeball: A True Underdog Story ~ 2004
Air Force One ~ 1997
Fear and Loathing in Las Vegas ~ 1998 
Ocean's Eleven ~ 2001 
Ocean's Twelve ~ 2004 
Ocean's Thirteen ~ 2007 
The Princess Bride ~ 1987
Boyz n the Hood ~ 1991 
Colors is a 1988
Training Day ~ 2001
The Adventures of Buckaroo Banzai: Across the 8th Dimension ~ 1984
The Ice Pirates ~ 1984
Pitch Perfect ~ 2012 
Interstellar ~ 2014
The Blood of Heroes ~ 1989
Rise of the Planet of the Apes ~ 2011
The Pelican Brief ~ 1993
Ricochet ~ 1991
Harry and the Hendersons ~ 1987
The Manhattan Project ~ 1986
Footloose ~ 1984
Twilight Zone: The Movie ~ 1983
All That Jazz ~ 1979
The Incredibles ~ 2004 
Contact ~ 1997
Hero ~ 2002 
Big Trouble in Little China ~ 1986
Furiosa: A Mad Max Saga ~ 2024
Coraline ~ 2009
Das Boot ~ 1981 
Talladega Nights: The Ballad of Ricky Bobby ~ 2006
Gremlins ~ 1984
Gremlins 2: The New Batch ~ 1990
Amadeus ~ 1984
The Hangover ~ 2009
South Park: Bigger, Longer & Uncut ~ 1999
Quills ~ 2000
Synecdoche, New York ~ 2008
Team America: World Police ~ 2004
Mad Max ~ 1979
Mad Max 2: The Road Warrior ~ 1981 
Lethal Weapon ~ 1987 
Lethal Weapon 2 ~ 1989
Mad Max Beyond Thunderdome ~ 1985
Mad Max - Fury Road ~ 2015
The Bourne Identity ~ 2002
Meet the Parents ~ 2000
Scary Movie ~ 2000
Event Horizon ~ 1997
Predator ~ 1987
A Scanner Darkly ~ 2006
28 Days Later ~ 2002
Zack and Miri Make a Porno ~ 2008
American Beauty ~ 1999
The Mask ~ 1994
Dumb and Dumber ~ 1994
There's Something About Mary ~ 1998
One Hour Photo ~ 2002 
Step Brothers ~ 2008
Unbreakable ~ 2000
Glass ~ 2019
In the Line of Fire ~ 1993 
Charlie and the Chocolate Factory ~ 1964
The Nightmare Before Christmas ~ 1993


"""

class Movie():
    def __init__(self, title, year):
        self._title = title.strip()
        self._year = int(year.strip())

    def title(self):
        return self._title

    def year(self):
        return self._year

    def dir(self):
        return f"""{re.sub(r"[^A-Za-z0-9]+", "-",
                      re.sub(r"!|'|\.", "", self.title().strip().split(":")[0].lower()))}--{self.year()}"""

                      

def get_movies():
    items = raw_list.splitlines()
    movies = []
    for item in items:
        parts = item.split("~")
        if len(parts) == 2:
            movies.append(Movie(parts[0], parts[1]))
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
== endblock 

== block content 
== filter md

- ? out of 4 stars

== endfilter
== endblock
""")




if __name__ == "__main__":
    movies = get_movies()
    make_dirs(movies)
    make_files(movies)

