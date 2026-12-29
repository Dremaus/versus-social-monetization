"""Dane quizow dla QuizVerse - jedno zrodlo prawdy dla generatora stron.

10 kategorii x 8 pytan. Format pytania:
    [tresc, [opcje...], indeks_poprawnej, wyjasnienie]
"""

CATEGORIES = [
    {
        "slug": "general-knowledge",
        "name": "General Knowledge",
        "emoji": "\U0001F9E0",
        "desc": "The classic mixed bag. Trivia from every corner of the world.",
        "questions": [
            ["What is the capital of Australia?", ["Sydney", "Melbourne", "Canberra", "Perth"], 2, "Canberra was purpose-built as a compromise between Sydney and Melbourne."],
            ["How many continents are there on Earth?", ["5", "6", "7", "8"], 2, "Seven: Asia, Africa, North America, South America, Antarctica, Europe, Oceania."],
            ["Which is the largest ocean?", ["Atlantic", "Indian", "Arctic", "Pacific"], 3, "The Pacific covers about 165 million square kilometres."],
            ["What does 'HTML' stand for?", ["HyperText Markup Language", "High Tech Modern Link", "Home Tool Markup List", "Hyperlink Text Mode"], 0, "HTML is the standard markup language of the web."],
            ["How many players are on a football (soccer) pitch per team?", ["9", "10", "11", "12"], 2, "Eleven, including the goalkeeper."],
            ["Which planet is known as the Red Planet?", ["Venus", "Mars", "Jupiter", "Mercury"], 1, "Iron oxide in the soil gives Mars its reddish colour."],
            ["What is the smallest prime number?", ["0", "1", "2", "3"], 2, "2 is the only even prime number."],
            ["In which country would you find the Eiffel Tower?", ["Italy", "Belgium", "France", "Spain"], 2, "It stands in Paris, France."],
        ],
    },
    {
        "slug": "science",
        "name": "Science",
        "emoji": "\U0001F52C",
        "desc": "Physics, chemistry and biology basics that never stop surprising people.",
        "questions": [
            ["What is the chemical symbol for gold?", ["Go", "Gd", "Au", "Ag"], 2, "From the Latin 'aurum'."],
            ["How many bones are in the adult human body?", ["186", "206", "226", "246"], 1, "Babies start with about 270; many fuse together."],
            ["What is the speed of light in a vacuum?", ["300 000 km/s", "150 000 km/s", "1 080 km/h", "30 000 km/s"], 0, "Roughly 299 792 kilometres per second."],
            ["Which gas do plants absorb from the air?", ["Oxygen", "Nitrogen", "Carbon dioxide", "Hydrogen"], 2, "CO2 is used during photosynthesis."],
            ["What is the hardest natural substance?", ["Quartz", "Diamond", "Steel", "Topaz"], 1, "Diamond scores 10 on the Mohs scale."],
            ["What does DNA stand for?", ["Deoxyribonucleic acid", "Dinucleic acid", "Double nucleus acid", "Deoxyrotic acid"], 0, "It carries the genetic instructions of living organisms."],
            ["Which blood type is the universal donor?", ["A+", "AB+", "O-", "B-"], 2, "O negative can be given to any patient."],
            ["At what temperature does water boil at sea level?", ["90 \u00b0C", "100 \u00b0C", "110 \u00b0C", "120 \u00b0C"], 1, "100 degrees Celsius equals 212 Fahrenheit."],
        ],
    },
    {
        "slug": "history",
        "name": "History",
        "emoji": "\U0001F3DB",
        "desc": "Dates, empires and turning points most people get wrong.",
        "questions": [
            ["In which year did World War II end?", ["1943", "1944", "1945", "1946"], 2, "Germany surrendered in May 1945, Japan in September."],
            ["Who was the first President of the United States?", ["Thomas Jefferson", "George Washington", "John Adams", "Abraham Lincoln"], 1, "Washington served 1789-1797."],
            ["Which empire built Machu Picchu?", ["Aztec", "Maya", "Inca", "Olmec"], 2, "Built for the Inca emperor Pachacuti around 1450."],
            ["When did the Berlin Wall fall?", ["1987", "1989", "1991", "1985"], 1, "On 9 November 1989."],
            ["Along which river did ancient Egyptian civilisation develop?", ["Tigris", "Euphrates", "Nile", "Jordan"], 2, "The Nile flood made Egypt possible."],
            ["Who wrote the Declaration of Independence?", ["Benjamin Franklin", "Thomas Jefferson", "John Hancock", "James Madison"], 1, "Jefferson drafted it in 1776."],
            ["Which country first landed a human on the Moon?", ["Soviet Union", "USA", "China", "France"], 1, "Apollo 11, July 1969."],
            ["What was the name of the ancient Roman currency?", ["Drachma", "Denarius", "Talent", "Shekel"], 1, "The denarius was the standard Roman coin."],
        ],
    },
    {
        "slug": "geography",
        "name": "Geography",
        "emoji": "\U0001F5FA",
        "desc": "Capitals, rivers, mountains and flags. No map allowed.",
        "questions": [
            ["Which is the longest river in the world?", ["Amazon", "Nile", "Yangtze", "Mississippi"], 1, "The Nile measures about 6 650 km."],
            ["What is the capital of Canada?", ["Toronto", "Vancouver", "Ottawa", "Montreal"], 2, "Ottawa, not Toronto."],
            ["Which country has the most time zones?", ["Russia", "USA", "France", "China"], 2, "Counting overseas territories, France has 12."],
            ["Which mountain is the highest above sea level?", ["K2", "Everest", "Kangchenjunga", "Makalu"], 1, "8 849 metres."],
            ["Which desert is the largest hot desert?", ["Gobi", "Kalahari", "Sahara", "Atacama"], 2, "The Sahara is roughly the size of the USA."],
            ["What is the smallest country by area?", ["Monaco", "San Marino", "Vatican City", "Nauru"], 2, "Vatican City covers about 0.49 km2."],
            ["Which sea is the saltiest large body of water?", ["Red Sea", "Dead Sea", "Mediterranean", "Black Sea"], 1, "Around 34% salinity."],
            ["On which continent is Mount Kilimanjaro?", ["Asia", "South America", "Africa", "Europe"], 2, "In Tanzania, Africa."],
        ],
    },
    {
        "slug": "pop-culture",
        "name": "Pop Culture",
        "emoji": "\U0001F3AC",
        "desc": "Music, celebrities and moments that broke the internet.",
        "questions": [
            ["Which band released the album 'Abbey Road'?", ["The Rolling Stones", "The Beatles", "Queen", "Pink Floyd"], 1, "Released in 1969."],
            ["Who played Iron Man in the Marvel films?", ["Chris Evans", "Robert Downey Jr.", "Mark Ruffalo", "Chris Hemsworth"], 1, "He started the role in 2008."],
            ["Which platform made short vertical videos mainstream?", ["TikTok", "Vimeo", "Flickr", "Twitch"], 0, "TikTok popularised the format from 2018."],
            ["What is the best-selling video game of all time?", ["GTA V", "Minecraft", "Tetris", "Wii Sports"], 1, "Over 300 million copies sold."],
            ["Which singer is known as the 'Queen of Pop'?", ["Beyonce", "Madonna", "Lady Gaga", "Rihanna"], 1, "A nickname she has held since the 1980s."],
            ["What year did the first iPhone launch?", ["2005", "2006", "2007", "2009"], 2, "Announced January 2007, on sale June 2007."],
            ["Which series is set in the fictional continent of Westeros?", ["The Witcher", "Game of Thrones", "Vikings", "The Wheel of Time"], 1, "Based on George R. R. Martin's books."],
            ["Who is the most-followed person on Instagram?", ["Cristiano Ronaldo", "Lionel Messi", "Selena Gomez", "Kylie Jenner"], 0, "The Portuguese footballer leads with over 600 million followers."],
        ],
    },
    {
        "slug": "technology",
        "name": "Technology",
        "emoji": "\U0001F4BB",
        "desc": "How the machines around you actually work.",
        "questions": [
            ["What does 'CPU' stand for?", ["Central Processing Unit", "Computer Power Unit", "Core Program Utility", "Central Print Unit"], 0, "The main processor of a computer."],
            ["Which company developed the Android operating system?", ["Apple", "Microsoft", "Google", "Samsung"], 2, "Google acquired it in 2005."],
            ["How many bits are in one byte?", ["4", "8", "16", "32"], 1, "Eight bits make a byte."],
            ["What does 'AI' stand for?", ["Automatic Input", "Artificial Intelligence", "Advanced Interface", "Applied Integration"], 1, "Artificial intelligence."],
            ["Which protocol secures websites with encryption?", ["FTP", "HTTP", "HTTPS", "SMTP"], 2, "The S stands for secure (TLS)."],
            ["Who co-founded Microsoft with Bill Gates?", ["Steve Jobs", "Paul Allen", "Steve Wozniak", "Larry Page"], 1, "Paul Allen, in 1975."],
            ["What does 'open source' mean?", ["Free of bugs", "Source code is publicly available", "Runs only on Linux", "Has no licence"], 1, "Anyone can inspect and modify the code."],
            ["Which unit is larger: gigabyte or megabyte?", ["Megabyte", "Gigabyte", "They are equal", "Depends on brand"], 1, "1 gigabyte equals 1024 megabytes."],
        ],
    },
    {
        "slug": "movies",
        "name": "Movies & TV",
        "emoji": "\U0001F37F",
        "desc": "Oscars, quotes and directors. For people who actually watch the credits.",
        "questions": [
            ["Which film won the first Academy Award for Best Picture?", ["Wings", "Sunrise", "The Jazz Singer", "Metropolis"], 0, "Wings won in 1929."],
            ["Who directed 'Jaws' and 'E.T.'?", ["George Lucas", "Steven Spielberg", "Ridley Scott", "Martin Scorsese"], 1, "Spielberg directed both."],
            ["In 'The Matrix', which pill does Neo take?", ["Blue", "Red", "Green", "White"], 1, "The red pill."],
            ["Which actor voices Woody in 'Toy Story'?", ["Tim Allen", "Tom Hanks", "Robin Williams", "Billy Crystal"], 1, "Tom Hanks voices Woody."],
            ["How many films are in the original 'Lord of the Rings' trilogy?", ["2", "3", "4", "5"], 1, "Three: Fellowship, Two Towers, Return of the King."],
            ["Which series features the character Walter White?", ["The Wire", "Breaking Bad", "Better Call Saul", "Narcos"], 1, "Played by Bryan Cranston."],
            ["What is the highest-grossing film of all time?", ["Titanic", "Avatar", "Avengers: Endgame", "Star Wars: The Force Awakens"], 1, "Avatar leads after re-releases."],
            ["Which studio produced 'Frozen'?", ["Pixar", "DreamWorks", "Disney", "Illumination"], 2, "Walt Disney Animation Studios, 2013."],
        ],
    },
    {
        "slug": "sports",
        "name": "Sports",
        "emoji": "\u26BD",
        "desc": "Records, rules and rivalries across every big league.",
        "questions": [
            ["How often are the Summer Olympics held?", ["Every 2 years", "Every 3 years", "Every 4 years", "Every 5 years"], 2, "Every four years."],
            ["Which country has won the most FIFA World Cups?", ["Germany", "Italy", "Brazil", "Argentina"], 2, "Brazil has five titles."],
            ["In tennis, what is a score of zero called?", ["Nil", "Love", "Duck", "Blank"], 1, "Love comes from 'l'oeuf', French for egg."],
            ["How many points is a touchdown worth in American football?", ["3", "5", "6", "7"], 2, "Six, plus the extra point attempt."],
            ["Which NBA team has won the most championships?", ["Lakers", "Bulls", "Celtics", "Warriors"], 2, "Boston Celtics, with 17+ titles."],
            ["What is the maximum break in snooker?", ["147", "155", "140", "150"], 0, "147 with all blacks, 155 with a free ball."],
            ["How long is a marathon?", ["40.0 km", "42.195 km", "45.0 km", "38.5 km"], 1, "42.195 kilometres."],
            ["Which sport uses a shuttlecock?", ["Squash", "Badminton", "Tennis", "Padel"], 1, "Badminton."],
        ],
    },
    {
        "slug": "food",
        "name": "Food & Drink",
        "emoji": "\U0001F355",
        "desc": "Origins of dishes you eat every week without thinking.",
        "questions": [
            ["Which country invented pizza as we know it?", ["Greece", "Italy", "France", "Spain"], 1, "Naples, Italy."],
            ["What is the main ingredient of guacamole?", ["Tomato", "Avocado", "Cucumber", "Pea"], 1, "Avocado, lime, onion and coriander."],
            ["Which spice is the most expensive by weight?", ["Vanilla", "Saffron", "Cardamom", "Cinnamon"], 1, "Saffron, hand-picked from crocus flowers."],
            ["Sushi originated in which country?", ["China", "Korea", "Japan", "Thailand"], 2, "Japan, though the pickled-fish technique came from China."],
            ["What gives dark chocolate its bitterness?", ["Sugar", "Cocoa", "Milk", "Butter"], 1, "Higher cocoa content means less sugar and more bitterness."],
            ["Which drink is made from fermented grapes?", ["Beer", "Wine", "Cider", "Sake"], 1, "Wine."],
            ["What is the main grain in traditional risotto?", ["Basmati", "Arborio rice", "Jasmine rice", "Bulgur"], 1, "Arborio, a short-grain rice."],
            ["Which country consumes the most coffee per capita?", ["Italy", "USA", "Finland", "Brazil"], 2, "Finland leads by a wide margin."],
        ],
    },
    {
        "slug": "animals",
        "name": "Animals & Nature",
        "emoji": "\U0001F98A",
        "desc": "Weird facts about creatures that share the planet with us.",
        "questions": [
            ["What is the largest animal ever known?", ["African elephant", "Blue whale", "Argentinosaurus", "Great white shark"], 1, "The blue whale can reach 30 metres."],
            ["How many hearts does an octopus have?", ["1", "2", "3", "4"], 2, "Two pump blood to the gills, one to the body."],
            ["Which bird is the fastest in a dive?", ["Eagle", "Peregrine falcon", "Swift", "Albatross"], 1, "Over 380 km/h."],
            ["What do bees make honey from?", ["Pollen", "Nectar", "Sap", "Dew"], 1, "Nectar collected from flowers."],
            ["Which animal has the longest lifespan?", ["Elephant", "Greenland shark", "Galapagos tortoise", "Parrot"], 1, "Greenland sharks can live over 400 years."],
            ["How many legs does a spider have?", ["6", "8", "10", "12"], 1, "Eight, that is why they are arachnids, not insects."],
            ["What is a group of lions called?", ["Herd", "Pack", "Pride", "Flock"], 2, "A pride."],
            ["Which mammal can truly fly?", ["Flying squirrel", "Bat", "Sugar glider", "Colugo"], 1, "Bats are the only true flying mammals."],
        ],
    },
]


def all_questions():
    """Plaska lista wszystkich pytan z nazwa kategorii."""
    out = []
    for cat in CATEGORIES:
        for q in cat["questions"]:
            out.append({"category": cat["name"], "slug": cat["slug"], "q": q})
    return out


def category(slug):
    for cat in CATEGORIES:
        if cat["slug"] == slug:
            return cat
    raise KeyError(slug)
