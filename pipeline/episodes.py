"""Episode content. Each segment = one shell-opening with three items.
Lines are lists of (lang, text[, who]) parts; the LAST "en" part of an aligned line is the English key word:
both tracks are shifted so the key word is spoken at the same moment, when it appears on screen.
who = "zip" -> spoken by Zıpzıp (own voice + mouth). Default speaker = Tosbi.

LENGTH RULE (lip sync, 2026-11-16): one video serves both audio tracks and the mouth follows the voice,
so every TR line must take about as long as its EN line (TR/EN ratio 0.8-1.25; the engine warns otherwise
and speeds TR up by at most 20%). Keep TR lines short (no extra filler), give EN lines a little more
(sounds, "Look!"), then check with: python3 pipeline/engine.py --check"""

SEGMENTS = {
    "colors": dict(
        word_color=["#E94B3C", "#FFC93C", "#3C8DE9"],
        items=[
            dict(kind="ball_red", name="red ball", tr_name="Kırmızı top", word="RED",
                 en=[("en", "Wow! A big ball!"), ("en", "Red!")], tr=[("tr", "Vay! Kırmızı!"), ("en", "Red!")]),
            dict(kind="ball_yellow", name="yellow ball", tr_name="Sarı top", word="YELLOW",
                 en=[("en", "Look, another ball!"), ("en", "Yellow!")], tr=[("tr", "Bir tane daha! Sarı!"), ("en", "Yellow!")]),
            dict(kind="ball_blue", name="blue ball", tr_name="Mavi top", word="BLUE",
                 en=[("en", "And one more..."), ("en", "Blue!")], tr=[("tr", "Ve... mavi!"), ("en", "Blue!")]),
        ],
        summary=dict(word="3 balls!", en=[("en", "Red, yellow, blue!"), ("en", "Three bouncy balls!")],
                     tr=[("tr", "Üç renkli top!"), ("en", "Three balls!")]),
    ),
    "animals": dict(
        word_color=["#E07A2E", "#8B5E3C", "#E0A800"],
        items=[
            dict(kind="cat", name="cat", tr_name="Kedi", word="CAT",
                 en=[("en", "Look! Meow, meow!"), ("en", "A cat!")], tr=[("tr", "Miyav, miyav! Kedi!"), ("en", "Cat!")]),
            dict(kind="dog", name="dog", tr_name="Köpek", word="DOG",
                 en=[("en", "Woof, woof, woof!"), ("en", "A dog!")], tr=[("tr", "Hav, hav! Köpek!"), ("en", "Dog!")]),
            dict(kind="duck", name="duck", tr_name="Ördek", word="DUCK",
                 en=[("en", "Quack, quack, quack!"), ("en", "A duck!")], tr=[("tr", "Vak, vak! Ördek!"), ("en", "Duck!")]),
        ],
        summary=dict(word="3 animals!", en=[("en", "Meow, woof, quack!"), ("en", "Three animal friends!")],
                     tr=[("tr", "Üç hayvan arkadaş!"), ("en", "Three animals!")]),
    ),
    "shapes": dict(
        word_color=["#2FA36B", "#7B4BC8", "#E86A1C"],
        items=[
            dict(kind="circle", name="circle", tr_name="Daire", word="CIRCLE",
                 en=[("en", "Look! It's round!"), ("en", "Circle!")], tr=[("tr", "Yuvarlak! Daire!"), ("en", "Circle!")]),
            dict(kind="square", name="square", tr_name="Kare", word="SQUARE",
                 en=[("en", "It has four sides!"), ("en", "Square!")], tr=[("tr", "Dört kenar! Kare!"), ("en", "Square!")]),
            dict(kind="triangle", name="triangle", tr_name="Üçgen", word="TRIANGLE",
                 en=[("en", "It has three points!"), ("en", "Triangle!")], tr=[("tr", "Üç köşe! Üçgen!"), ("en", "Triangle!")]),
        ],
        summary=dict(word="3 shapes!", en=[("en", "Circle, square, triangle!"), ("en", "Three shapes!")],
                     tr=[("tr", "Üç güzel şekil!"), ("en", "Three shapes!")]),
    ),
    "fruits": dict(
        word_color=["#E63946", "#E0A800", "#F07B00"],
        items=[
            dict(kind="apple", name="apple", tr_name="Elma", word="APPLE",
                 en=[("en", "Yummy! Crunch, crunch!"), ("en", "Apple!")], tr=[("tr", "Kıtır kıtır! Elma!"), ("en", "Apple!")]),
            dict(kind="banana", name="banana", tr_name="Muz", word="BANANA",
                 en=[("en", "Long and yellow!"), ("en", "Banana!")], tr=[("tr", "Uzun ve sarı!"), ("en", "Banana!")]),
            dict(kind="orange", name="orange", tr_name="Portakal", word="ORANGE",
                 en=[("en", "Round and juicy!"), ("en", "Orange!")], tr=[("tr", "Sulu portakal!"), ("en", "Orange!")]),
        ],
        summary=dict(word="3 fruits!", en=[("en", "Yum, yum, yum!"), ("en", "Three yummy fruits!")],
                     tr=[("tr", "Üç güzel meyve!"), ("en", "Three fruits!")]),
    ),
    "farm": dict(
        word_color=["#8B5E3C", "#7B4BC8", "#E94B3C"],
        items=[
            dict(kind="cow", name="cow", tr_name="İnek", word="COW",
                 en=[("en", "Moo, moo! Look!"), ("en", "A cow!")], tr=[("tr", "Mö, mö! İnek!"), ("en", "Cow!")]),
            dict(kind="sheep", name="sheep", tr_name="Koyun", word="SHEEP",
                 en=[("en", "Baa, baa! Look!"), ("en", "A sheep!")], tr=[("tr", "Me, me! Koyun!"), ("en", "Sheep!")]),
            dict(kind="chicken", name="chicken", tr_name="Tavuk", word="CHICKEN",
                 en=[("en", "Cluck, cluck, cluck!"), ("en", "A chicken!")], tr=[("tr", "Gıt gıdak! Tavuk!"), ("en", "Chicken!")]),
        ],
        summary=dict(word="Farm friends!", en=[("en", "Moo! Baa! Cluck!"), ("en", "Three farm friends!")],
                     tr=[("tr", "Üç hayvan!"), ("en", "Farm friends!")]),
    ),
    "things": dict(
        word_color=["#3C8DE9", "#E94B3C", "#7B4BC8"],
        items=[
            dict(kind="cup", name="cup", tr_name="Bardak", word="CUP",
                 en=[("en", "Sip, sip, sip!"), ("en", "A cup!")], tr=[("tr", "Höp höp! Bardak!"), ("en", "Cup!")]),
            dict(kind="hat", name="hat", tr_name="Şapka", word="HAT",
                 en=[("en", "It goes on my head!"), ("en", "A hat!")], tr=[("tr", "Başıma! Şapka!"), ("en", "Hat!")]),
            dict(kind="shoe", name="shoe", tr_name="Ayakkabı", word="SHOE",
                 en=[("en", "It goes on my foot!"), ("en", "A shoe!")], tr=[("tr", "Ayağıma! Ayakkabı!"), ("en", "Shoe!")]),
        ],
        summary=dict(word="3 things!", en=[("en", "Cup, hat and shoe!"), ("en", "Three things!")],
                     tr=[("tr", "Üç eşya!"), ("en", "Three things!")]),
    ),
    # First episode with Zıpzıp (theme: taking turns). friend=True -> Zıpzıp hops in after the question.
    "vehicles": dict(
        friend=True,
        word_color=["#E94B3C", "#E0A800", "#3C8DE9"],
        items=[
            dict(kind="car", name="car", tr_name="Araba", word="CAR",
                 en=[("en", "Beep, beep, beep!"), ("en", "A car!")], tr=[("tr", "Bip, bip! Araba!"), ("en", "Car!")]),
            dict(kind="bus", name="bus", tr_name="Otobüs", word="BUS",
                 en=[("en", "My turn! Honk, honk, honk!", "zip"), ("en", "A bus!", "zip")],
                 tr=[("tr", "Sıra bende! Otobüs!", "zip"), ("en", "Bus!", "zip")]),
            dict(kind="boat", name="boat", tr_name="Tekne", word="BOAT",
                 en=[("en", "Your turn, Tosbi!", "zip"), ("en", "Splash, splash!"), ("en", "A boat!")],
                 tr=[("tr", "Sıra sende!", "zip"), ("tr", "Şıpır! Tekne!"), ("en", "Boat!")]),
        ],
        summary=dict(word="3 vehicles!", en=[("en", "Car, bus and boat!"), ("en", "Three vehicles!")],
                     tr=[("tr", "Üç taşıt!"), ("en", "Three vehicles!")]),
    ),
    # ---- week 2026-11-23 (data: animal sounds + everyday objects lead; see PERFORMANCE.md)
    "sounds": dict(
        word_color=["#E0A800", "#8B5E3C", "#2FA36B"],
        items=[
            dict(kind="bee", name="bee", tr_name="Arı", word="BEE",
                 en=[("en", "Buzz, buzz, buzz!"), ("en", "A bee!")], tr=[("tr", "Vızz, vızz! Arı!"), ("en", "Bee!")]),
            dict(kind="horse", name="horse", tr_name="At", word="HORSE",
                 en=[("en", "Neigh! Clip, clop!"), ("en", "A horse!")], tr=[("tr", "Iii-ha! Tıgıdık!"), ("en", "Horse!")]),
            dict(kind="frog", name="frog", tr_name="Kurbağa", word="FROG",
                 en=[("en", "Ribbit, ribbit, ribbit!"), ("en", "A frog!")], tr=[("tr", "Vrak, vrak! Kurbağa!"), ("en", "Frog!")]),
        ],
        summary=dict(word="Animal sounds!", en=[("en", "Buzz! Neigh! Ribbit!"), ("en", "Three animal friends!")],
                     tr=[("tr", "Üç hayvan arkadaş!"), ("en", "Animal friends!")]),
    ),
    "sea": dict(
        word_color=["#3C8DE9", "#E94B3C", "#7B4BC8"],
        items=[
            dict(kind="fish", name="fish", tr_name="Balık", word="FISH",
                 en=[("en", "Blub, blub, blub!"), ("en", "A fish!")], tr=[("tr", "Blup, blup! Balık!"), ("en", "Fish!")]),
            dict(kind="crab", name="crab", tr_name="Yengeç", word="CRAB",
                 en=[("en", "Snip, snap! Snip, snap!"), ("en", "A crab!")], tr=[("tr", "Çıt, çıt! Yengeç!"), ("en", "Crab!")]),
            dict(kind="octopus", name="octopus", tr_name="Ahtapot", word="OCTOPUS",
                 en=[("en", "Look! Eight wiggly arms!"), ("en", "An octopus!")], tr=[("tr", "Sekiz kol! Ahtapot!"), ("en", "Octopus!")]),
        ],
        summary=dict(word="Sea friends!", en=[("en", "Fish, crab, octopus!"), ("en", "Three sea friends!")],
                     tr=[("tr", "Üç deniz arkadaşı!"), ("en", "Sea friends!")]),
    ),
    # Zıpzıp's 2nd episode, theme: sharing. friend_lines override the default hello / take-turns / bye lines.
    "food": dict(
        friend=True,
        friend_lines=dict(
            hello=dict(en=[("en", "Hi Tosbi! I'm Zipzip!", "zip"), ("en", "I'm so hungry!", "zip")],
                       tr=[("tr", "Merhaba! Ben Zıpzıp! Çok açım!", "zip")]),
            lesson=dict(en=[("en", "Hi Zipzip! Okay!"), ("en", "Let's share!")],
                        tr=[("tr", "Tamam, paylaşalım!"), ("en", "Let's share!")], word="Let's share!"),
            bye=dict(en=[("en", "Sharing is so much fun!", "zip")], tr=[("tr", "Paylaşmak güzel!", "zip")]),
        ),
        word_color=["#3C8DE9", "#C77A2E", "#E0A800"],
        items=[
            dict(kind="milk", name="milk", tr_name="Süt", word="MILK",
                 en=[("en", "Glug, glug, glug!"), ("en", "Milk!")], tr=[("tr", "Lık, lık! Süt!"), ("en", "Milk!")]),
            dict(kind="bread", name="bread", tr_name="Ekmek", word="BREAD",
                 en=[("en", "Can I have some?", "zip"), ("en", "Yes!"), ("en", "Bread!")],
                 tr=[("tr", "Bana da?", "zip"), ("tr", "Tabii!"), ("en", "Bread!")]),
            dict(kind="egg", name="egg", tr_name="Yumurta", word="EGG",
                 en=[("en", "Thank you, Tosbi!", "zip"), ("en", "An egg!", "zip")],
                 tr=[("tr", "Teşekkürler Tosbi!", "zip"), ("en", "Egg!", "zip")]),
        ],
        summary=dict(word="Breakfast!", en=[("en", "Milk, bread and egg!"), ("en", "Yummy breakfast!")],
                     tr=[("tr", "Süt, ekmek, yumurta!"), ("en", "Breakfast!")]),
    ),
    # ---- week 2026-11-30 (data: colors Short = best Short; long videos best per video; vidIQ: opposites Shorts 15-238x)
    "colors2": dict(
        word_color=["#2FA36B", "#7B4BC8", "#E86A1C"],
        items=[
            dict(kind="ball_green", name="green ball", tr_name="Yeşil top", word="GREEN",
                 en=[("en", "Wow! A new ball!"), ("en", "Green!")], tr=[("tr", "Vay! Yeşil!"), ("en", "Green!")]),
            dict(kind="ball_purple", name="purple ball", tr_name="Mor top", word="PURPLE",
                 en=[("en", "Look, another ball!"), ("en", "Purple!")], tr=[("tr", "Bir tane daha! Mor!"), ("en", "Purple!")]),
            dict(kind="ball_orange", name="orange ball", tr_name="Turuncu top", word="ORANGE",
                 en=[("en", "And one more..."), ("en", "Orange!")], tr=[("tr", "Ve... turuncu!"), ("en", "Orange!")]),
        ],
        summary=dict(word="3 colors!", en=[("en", "Green, purple, orange!"), ("en", "Three new colors!")],
                     tr=[("tr", "Yeşil, mor, turuncu!"), ("en", "Three colors!")]),
    ),
    "weather": dict(
        word_color=["#E0A800", "#3C8DE9", "#5AAFE0"],
        items=[
            dict(kind="sun", name="sun", tr_name="Güneş", word="SUN",
                 en=[("en", "It's warm and bright!"), ("en", "The sun!")], tr=[("tr", "Sıcacık! Güneş!"), ("en", "Sun!")]),
            dict(kind="rain", name="rain", tr_name="Yağmur", word="RAIN",
                 en=[("en", "Drip, drop, drip, drop!"), ("en", "Rain!")], tr=[("tr", "Damla damla! Yağmur!"), ("en", "Rain!")]),
            dict(kind="snowman", name="snow", tr_name="Kar", word="SNOW",
                 en=[("en", "Brrr! It's so cold!"), ("en", "Snow!")], tr=[("tr", "Brrr! Kar yağıyor!"), ("en", "Snow!")]),
        ],
        summary=dict(word="Weather!", en=[("en", "Sun, rain and snow!"), ("en", "The weather!")],
                     tr=[("tr", "Güneş, yağmur, kar!"), ("en", "Weather!")]),
    ),
    # Zıpzıp's 3rd episode, theme: patience (waiting). Items are opposite PAIRS -> custom say / quiz lines.
    "opposites": dict(
        friend=True,
        friend_lines=dict(
            hello=dict(en=[("en", "Hi Tosbi! I'm Zipzip!", "zip"), ("en", "Hurry, hurry, hurry!", "zip")],
                       tr=[("tr", "Merhaba! Ben Zıpzıp! Çabuk, çabuk!", "zip")]),
            lesson=dict(en=[("en", "Hi Zipzip! Slow down."), ("en", "Let's wait!")],
                        tr=[("tr", "Yavaş ol Zıpzıp."), ("en", "Let's wait!")], word="Let's wait!"),
            bye=dict(en=[("en", "Waiting is not so hard!", "zip")], tr=[("tr", "Beklemek kolaymış!", "zip")]),
        ),
        word_color=["#E94B3C", "#E86A1C", "#2BB3A3"],
        items=[
            dict(kind="big_small", name="big ball", tr_name="Büyük top", word="BIG &amp; SMALL", say="Big and small!",
                 quiz_word="BIG", quiz_say="Big!",
                 en=[("en", "One big, one small!"), ("en", "Big and small!")],
                 tr=[("tr", "Biri büyük, biri küçük!"), ("en", "Big and small!")]),
            dict(kind="hot_cold", name="hot cup", tr_name="Sıcak bardak", word="HOT &amp; COLD", say="Hot and cold!",
                 quiz_word="HOT", quiz_say="Hot!",
                 en=[("en", "Can I touch it?", "zip"), ("en", "Wait! It's hot!"), ("en", "Hot and cold!")],
                 tr=[("tr", "Dokunayım mı?", "zip"), ("tr", "Dur! Sıcak!"), ("en", "Hot and cold!")]),
            dict(kind="fast_slow", name="snail", tr_name="Salyangoz", word="FAST &amp; SLOW", say="Fast and slow!",
                 quiz_word="SLOW", quiz_say="Slow!",
                 en=[("en", "Zoom! I'm fast!", "zip"), ("en", "I'm slow."), ("en", "Fast and slow!")],
                 tr=[("tr", "Vın! Ben hızlıyım!", "zip"), ("tr", "Ben yavaşım."), ("en", "Fast and slow!")]),
        ],
        summary=dict(word="Opposites!", en=[("en", "Big, small, hot, cold!"), ("en", "Opposites!")],
                     tr=[("tr", "Zıt kelimeler!"), ("en", "Opposites!")]),
    ),
    # ---- week 2026-12-07 (data: animal sounds = best Short 32 views; vidIQ: animal-sound / safari-sound Shorts 17-298x,
    #      cold-weather words trending in December)
    "zoo": dict(
        word_color=["#D9822B", "#6B7FA0", "#9A6236"],
        items=[
            dict(kind="lion", name="lion", tr_name="Aslan", word="LION",
                 en=[("en", "Roar! A happy roar!"), ("en", "A lion!")], tr=[("tr", "Hırrr! Aslan!"), ("en", "Lion!")]),
            dict(kind="elephant", name="elephant", tr_name="Fil", word="ELEPHANT", tr_where="Koca fil nerede?",
                 en=[("en", "Toot, toot! Look!"), ("en", "An elephant!")], tr=[("tr", "Tuut, tuut! Fil!"), ("en", "Elephant!")]),
            dict(kind="monkey", name="monkey", tr_name="Maymun", word="MONKEY",
                 en=[("en", "Ooh, ooh! Aah, aah!"), ("en", "A monkey!")], tr=[("tr", "U, u! A, a! Maymun!"), ("en", "Monkey!")]),
        ],
        summary=dict(word="Zoo friends!", en=[("en", "Roar! Toot! Ooh, ooh!"), ("en", "Three zoo friends!")],
                     tr=[("tr", "Hayvanat bahçesi!"), ("en", "Zoo friends!")]),
    ),
    "winter": dict(
        word_color=["#E94B3C", "#2BB3A3", "#3C8DE9"],
        items=[
            dict(kind="coat", name="coat", tr_name="Mont", word="COAT",
                 en=[("en", "Brrr! It's cold outside!"), ("en", "A coat!")], tr=[("tr", "Brrr! Hava soğuk! Mont!"), ("en", "Coat!")]),
            dict(kind="scarf", name="scarf", tr_name="Atkı", word="SCARF",
                 en=[("en", "Nice and warm!"), ("en", "A scarf!")], tr=[("tr", "Sıcacık! Atkı!"), ("en", "Scarf!")]),
            dict(kind="mittens", name="mittens", tr_name="Eldiven", word="MITTENS", where="Where are the mittens?",
                 en=[("en", "For my two hands!"), ("en", "Mittens!")], tr=[("tr", "Ellere! Eldiven!"), ("en", "Mittens!")]),
        ],
        summary=dict(word="Warm clothes!", en=[("en", "Coat, scarf, mittens!"), ("en", "Warm and cozy!")],
                     tr=[("tr", "Mont, atkı, eldiven!"), ("en", "Warm and cozy!")]),
    ),
    # Zıpzıp's 4th episode, theme: playing together (sharing toys, asking "Can I play too?").
    "toys": dict(
        friend=True,
        friend_lines=dict(
            hello=dict(en=[("en", "Hi Tosbi! I'm Zipzip!", "zip"), ("en", "I want all the toys!", "zip")],
                       tr=[("tr", "Merhaba! Ben Zıpzıp! Hepsi benim!", "zip")]),
            lesson=dict(en=[("en", "Hi Zipzip! Okay!"), ("en", "Let's play together!")],
                        tr=[("tr", "Tamam, beraber oynayalım!"), ("en", "Play together!")], word="Play together!"),
            bye=dict(en=[("en", "Playing together is fun!", "zip")], tr=[("tr", "Beraber oynamak güzel!", "zip")]),
        ),
        word_color=["#C98B52", "#4CC38A", "#E94B3C"],
        items=[
            dict(kind="teddy", name="teddy bear", tr_name="Ayıcık", word="TEDDY BEAR", say="Teddy bear!",
                 en=[("en", "So soft and cuddly!"), ("en", "A teddy bear!")], tr=[("tr", "Yumuşacık! Ayıcık!"), ("en", "Teddy bear!")]),
            dict(kind="blocks", name="blocks", tr_name="Bloklar", word="BLOCKS", where="Where are the blocks?",
                 en=[("en", "Can I play too?", "zip"), ("en", "Yes! Let's build!"), ("en", "Blocks!")],
                 tr=[("tr", "Ben de?", "zip"), ("tr", "Gel, yapalım!"), ("en", "Blocks!")]),
            dict(kind="kite", name="kite", tr_name="Uçurtma", word="KITE",
                 en=[("en", "Thank you, Tosbi!", "zip"), ("en", "Whoosh! Up, up!"), ("en", "A kite!")],
                 tr=[("tr", "Teşekkürler Tosbi!", "zip"), ("tr", "Vuuu! Uçurtma!"), ("en", "Kite!")]),
        ],
        summary=dict(word="3 toys!", en=[("en", "Teddy, blocks and kite!"), ("en", "Three toys!")],
                     tr=[("tr", "Üç oyuncak!"), ("en", "Three toys!")]),
    ),
    # ---- week 2026-12-14 (data: ep06 animal sounds 138 views / 8.6x breakout, zoo sounds best start of last week;
    #      vidIQ: "guess the animal sound" Shorts 11-231x). ONE experiment: the "guess the sound" format (item.guess):
    #      sound clue + "?" bubble first, then the shell pops and reveals the animal.
    "guess": dict(
        word_color=["#8B5E3C", "#E0A800", "#E86A8E"],
        items=[
            dict(kind="cow", name="cow", tr_name="İnek", word="COW",
                 guess=dict(en=[("en", "Listen! Moo, moo!"), ("en", "Who is it?")], tr=[("tr", "Dinle! Mö, mö!"), ("en", "Who is it?")]),
                 en=[("en", "Yes! Look!"), ("en", "A cow!")], tr=[("tr", "Evet! İnek!"), ("en", "Cow!")]),
            dict(kind="duck", name="duck", tr_name="Ördek", word="DUCK",
                 guess=dict(en=[("en", "Listen! Quack, quack!"), ("en", "Who is it?")], tr=[("tr", "Dinle! Vak, vak!"), ("en", "Who is it?")]),
                 en=[("en", "Yes! You got it!"), ("en", "A duck!")], tr=[("tr", "Bildin! Ördek!"), ("en", "Duck!")]),
            dict(kind="pig", name="pig", tr_name="Domuz", word="PIG",
                 guess=dict(en=[("en", "Listen! Oink, oink!"), ("en", "Who is it?")], tr=[("tr", "Dinle! Hort, hort!"), ("en", "Who is it?")]),
                 en=[("en", "Hooray! Look!"), ("en", "A pig!")], tr=[("tr", "Yaşasın! Domuz!"), ("en", "Pig!")]),
        ],
        summary=dict(word="Great job!", en=[("en", "Moo! Quack! Oink!"), ("en", "Great job!")],
                     tr=[("tr", "Hepsini bildin!"), ("en", "Great job!")]),
    ),
    "sounds2": dict(
        word_color=["#9A7B4F", "#6B7FA0", "#8A8FA0"],
        items=[
            dict(kind="goat", name="goat", tr_name="Keçi", word="GOAT",
                 en=[("en", "Maa, maa! Look!"), ("en", "A goat!")], tr=[("tr", "Mee, mee! Keçi!"), ("en", "Goat!")]),
            dict(kind="donkey", name="donkey", tr_name="Eşek", word="DONKEY",
                 en=[("en", "Hee-haw! Hee-haw!"), ("en", "A donkey!")], tr=[("tr", "Aiii, aiii! Eşek!"), ("en", "Donkey!")]),
            dict(kind="mouse", name="mouse", tr_name="Fare", word="MOUSE",
                 en=[("en", "Squeak, squeak, squeak!"), ("en", "A mouse!")], tr=[("tr", "Vık, vık! Fare!"), ("en", "Mouse!")]),
        ],
        summary=dict(word="Animal sounds!", en=[("en", "Maa! Hee-haw! Squeak!"), ("en", "Three animal friends!")],
                     tr=[("tr", "Üç hayvan arkadaş!"), ("en", "Animal friends!")]),
    ),
    # Zıpzıp's 5th episode, theme: patience / being quiet in the forest (so the animals come out).
    "forest": dict(
        friend=True,
        friend_lines=dict(
            hello=dict(en=[("en", "Hi Tosbi! I'm Zipzip!", "zip"), ("en", "Hello, forest!", "zip")],
                       tr=[("tr", "Merhaba! Ben Zıpzıp! Selam orman!", "zip")]),
            lesson=dict(en=[("en", "Hi Zipzip! Shh..."), ("en", "Let's be quiet!")],
                        tr=[("tr", "Şşş, Zıpzıp."), ("en", "Let's be quiet!")], word="Shh... quiet!"),
            bye=dict(en=[("en", "Being quiet is fun!", "zip")], tr=[("tr", "Sessiz olmak güzel!", "zip")]),
        ),
        word_color=["#2F8FD8", "#8A6A4F", "#D9823B"],
        items=[
            dict(kind="bird", name="bird", tr_name="Kuş", word="BIRD",
                 en=[("en", "Tweet, tweet, tweet!"), ("en", "A bird!")], tr=[("tr", "Cik, cik! Kuş!"), ("en", "Bird!")]),
            dict(kind="owl", name="owl", tr_name="Baykuş", word="OWL",
                 en=[("en", "Can I shout?", "zip"), ("en", "Shh! Hoo, hoo!"), ("en", "An owl!")],
                 tr=[("tr", "Bağırayım mı?", "zip"), ("tr", "Şşş! Hu, hu!"), ("en", "Owl!")]),
            dict(kind="squirrel", name="squirrel", tr_name="Sincap", word="SQUIRREL",
                 en=[("en", "I can wait!", "zip"), ("en", "Nibble, nibble!"), ("en", "A squirrel!")],
                 tr=[("tr", "Bekleyebilirim!", "zip"), ("tr", "Kıtır kıtır!"), ("en", "Squirrel!")]),
        ],
        summary=dict(word="Forest friends!", en=[("en", "Tweet! Hoo! Nibble!"), ("en", "Forest friends!")],
                     tr=[("tr", "Orman arkadaşları!"), ("en", "Forest friends!")]),
    ),
}

INTRO = dict(en=[("en", "Hi friends! I'm Tosbi!")], tr=[("tr", "Merhaba! Ben Tosbi!")])
ASK = dict(en=[("en", "What's inside my shell today?")], tr=[("tr", "Kabuğumda ne var acaba?")])
ASK_AGAIN = dict(en=[("en", "Let's see what else is inside!")], tr=[("tr", "Başka ne var bakalım?")])
KNOCK = dict(en=[("en", "Let's knock!"), ("en", "Knock, knock!")], tr=[("tr", "Tıklatalım!"), ("en", "Knock, knock!")])
REPEAT = dict(en=[("en", "Say it with me!")], tr=[("tr", "Sen de söyle!")])
COUNT = dict(en=[("en", "Let's count them!")], tr=[("tr", "Hadi sayalım!")])
NUMS = [[("en", "One!")], [("en", "Two!")], [("en", "Three!")]]
OUTRO = dict(en=[("en", "What will be in my shell tomorrow?"), ("en", "Bye-bye!")],
             tr=[("tr", "Yarın görüşürüz!"), ("en", "Bye-bye!")])

QUIZ_INTRO = dict(en=[("en", "Let's play a game!")], tr=[("tr", "Hadi oynayalım!")])


def say(it):
    """Spoken key word of an item (pairs like 'Big and small!' set it explicitly)."""
    return it.get("say") or it["word"].capitalize() + "!"


def quiz_q(it):
    return [("en", it.get("where") or f"Where is the {it['name']}?")], [("tr", it.get("tr_where") or f"{it['tr_name']} nerede?")]


def quiz_a(it):
    w = [("en", it.get("quiz_say") or say(it))]
    return [("en", "There it is!")] + w, [("tr", "İşte orada!")] + w


FRIEND_HELLO = dict(en=[("en", "Hi Tosbi! I'm Zipzip!", "zip"), ("en", "Me first! Me first!", "zip")],
                    tr=[("tr", "Merhaba Tosbi! Ben Zıpzıp! Önce ben!", "zip")])
TAKE_TURNS = dict(en=[("en", "Hi Zipzip! Okay!"), ("en", "Let's take turns!")],
                  tr=[("tr", "Tamam Zıpzıp, sırayla!"), ("en", "Take turns!")], word="Take turns!")
FRIEND_BYE = dict(en=[("en", "Taking turns is fun!", "zip")], tr=[("tr", "Sırayla çok eğlenceli!", "zip")])


def friend_lines(seg):
    """Zıpzıp's hello / lesson / bye lines: per-segment theme (friend_lines) or the default taking-turns lines."""
    d = dict(hello=FRIEND_HELLO, lesson=TAKE_TURNS, bye=FRIEND_BYE)
    d.update(seg.get("friend_lines", {}))
    return d
