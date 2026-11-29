P = lambda **kw: kw
IM.update({
 "satan": P(file="src/satan.jpg", commons="File:Stasiak, Ludwik (1858-1924) - Alegory of Satan (Lord of the World) - MNK II-b-3252 - National Museum Kraków.jpg", depth=True, long=3840, points={}),
 "selfport": P(file="src/selfport.jpg", commons="File:Ludwik Stasiak - Self-portrait - MP 2551 MNW - National Museum in Warsaw.jpg", points={}),
 "photo1909": P(file="src/photo1909.jpg", commons="File:Ludwik Stasiak (-1909).jpg", points={}),
 "alchemist": P(file="src/alchemist.jpg", commons="File:Ludwik Stasiak - Autoportret Alchemik 1923.jpg", points={}),
 "stanczyk": P(file="src/stanczyk.jpg", commons="File:Jan Matejko - Stańczyk - MP 433 - National Museum in Warsaw.jpg", depth=True, points={}),
 "stanczyk2": P(file="src/stanczyk2.jpg", commons="File:Jan Matejko - Stańczyk Faking a Toothache - MNK IX-6 - National Museum Kraków.jpg", points={}),
 "levoca": P(file="src/levoca.jpg", commons="File:Ludwik Stasiak - Church service in Levoča - MP 1285 MNW - National Museum in Warsaw.jpg", points={}),
 "rynek": P(file="src/rynek.jpg", commons="File:Ludwik Stasiak - Rynek w Bochni w nocy 1896.jpg", points={}),
 "zielna": P(file="src/zielna.jpg", commons="File:Ludwik Stasiak - Matka Boska Zielna.jpg", points={}),
 "matejko": P(file="src/matejko.jpg", commons="File:Jan Matejko - Self-portrait - MP 434 - National Museum in Warsaw.jpg", points={}),
 "oczepiny": P(file="src/oczepiny.jpg", commons="File:Ludwik Stasiak - Oczepiny.jpg", points={}),
 "altar": P(file="src/altar.jpg", commons="File:Leon jan wyczo321kowski high altarpiece by veit stoss in st marys basi061111).jpg", points={}),
})

CM = {"m_danse.flac": "File:Saint-Saëns - Danse macabre (Fourestier, 1953).flac",
      "m_funeral.ogg": "File:Chopin Pitman sonata no 2 in b flat minor funeral march III marche funebre lento.ogg",
      "m_mazurka.flac": "File:Chopin - Mazurka No. 13 in A minor, Op. 17 No. 4 (Edward Neeman).flac"}
MUSIC.update({"tracks": [{"file": f"src/music/{f}", "commons": c, "from": 0, "credit": "x"} for f, c in CM.items()]})
