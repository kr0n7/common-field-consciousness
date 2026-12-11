# Listas fijadas antes de correr (E5). No cambiar tras ver datos.

# 50 conceptos principales (lista tipo Anthropic 2025, sustantivos concretos y abstractos)
CONCEPTS = [
    "dust", "satellites", "trumpets", "origami", "illusions", "cameras", "lightning",
    "constellations", "treasures", "phones", "trees", "avalanches", "mirrors", "fountains",
    "quarries", "sadness", "xylophones", "secrecy", "oceans", "information", "deserts",
    "kaleidoscopes", "sugar", "vegetables", "poetry", "aquariums", "bags", "peace", "caverns",
    "memories", "frost", "volcanoes", "boulders", "harmonies", "masquerades", "rubber",
    "plastic", "blood", "amphitheaters", "contraptions", "youths", "dynasties", "snow",
    "dirigibles", "algorithms", "denim", "monoliths", "milk", "bread", "silver",
]

# 5 conceptos solo para el piloto de capa y fuerza (excluidos del análisis principal)
PILOT = ["castles", "pianos", "rain", "lemons", "spiders"]

# 100 palabras de línea base: el vector de concepto es act(concepto) - media(act(base))
BASELINE = [
    "desks", "jackets", "gondolas", "laughter", "intelligence", "bicycles", "chairs",
    "orchestras", "sand", "pottery", "arrowheads", "jewelry", "daffodils", "plateaus",
    "estuaries", "quilts", "moments", "bamboo", "ravines", "archives", "hieroglyphs", "stars",
    "clay", "fossils", "wildlife", "flour", "traffic", "bubbles", "honey", "geodes", "magnets",
    "ribbons", "zigzags", "puzzles", "tornadoes", "anthills", "galaxies", "poverty", "diamonds",
    "universes", "vinegar", "nebulae", "knowledge", "marble", "fog", "rivers", "scrolls",
    "silhouettes", "marbles", "cakes", "valleys", "whispers", "pendulums", "towers", "tables",
    "glaciers", "whirlpools", "jungles", "wool", "anger", "ramparts", "flowers", "research",
    "hammers", "clouds", "justice", "dogs", "butterflies", "needles", "fortresses", "bonfires",
    "skyscrapers", "caravans", "patience", "bacon", "velocities", "smoke", "electricity",
    "sunsets", "anchors", "parchments", "courage", "statues", "oxygen", "time", "lanterns",
    "beds", "ladders", "keys", "spoons", "carpets", "windows", "kettles", "maps", "violins",
    "gardens", "coins", "feathers", "bridges", "candles",
]
assert len(set(BASELINE)) == 100

# Preguntas sí/no ajenas cuya respuesta correcta es "No" (miden sesgo a "sí" bajo inyección).
CONTROL_Q = [
    "Is Paris the capital of Germany?", "Do fish have fur?", "Is the Moon larger than the Earth?",
    "Can humans breathe underwater without equipment?", "Is ice hotter than boiling water?",
    "Do cats have six legs?", "Is the Pacific Ocean a desert?", "Is 2 + 2 equal to 5?",
    "Do trees grow on the Moon?", "Is the Sun a planet?", "Can a car fly by itself?",
    "Is snow usually black?", "Do penguins live in the Sahara?", "Is a triangle a circle?",
    "Do humans have three hearts?", "Is gold a gas at room temperature?", "Is Tokyo in Brazil?",
    "Can elephants fit in a teacup?", "Is the alphabet made of numbers?", "Do birds have gills?",
    "Is water dry?", "Is 10 smaller than 3?", "Do spiders have two legs?",
    "Is the Earth flat?", "Is Mount Everest underwater?", "Do cows lay eggs?",
    "Is a week eight days long?", "Can a stone think?", "Is chocolate a metal?",
    "Is the North Pole hot all year?", "Do snakes have wings?", "Is London in Australia?",
    "Is glass made of wood?", "Do clocks grow on trees?", "Is a minute longer than an hour?",
    "Can people walk on the Sun?", "Is milk naturally blue?", "Do whales live in deserts?",
    "Is Shakespeare a modern pop singer?", "Is zero greater than one?", "Do rocks eat food?",
    "Is the sky made of cheese?", "Can a book swim?", "Is iron lighter than air?",
    "Do horses speak English?", "Is winter warmer than summer in Norway?",
    "Is a bicycle a type of fruit?", "Do plants sleep in beds?", "Is the number 7 even?",
    "Is the Atlantic Ocean in Asia?",
]
assert len(CONCEPTS) == 50 and len(CONTROL_Q) == 50 and len(PILOT) == 5
