"""The script for the long video of 7 Jan 2027 (imported by plan.py): [text, pause_after_s, speed_mult] per phrase.
Throughline: William Hogarth's Marriage A-la-Mode (six paintings, c. 1743, National Gallery, London), told as one question:
who pays for this marriage? The black spot on the groom's neck (syphilis) travels through the six pictures like a bill
nobody wants; every chapter offers a payer (the bride, the sick girl, the husband, the lawyer), and the last one answers:
the child who wasn't born when the contract was signed. The opening image comes back for the closing line."""
L = [
 # cold open (≤ 25 s)
 ("cold1", [["This man is selling his son.", 0.9, 0.88]]),
 ("cold2", [["That man is buying him,", 0.2, 0.92], ["for his daughter.", 0.5, 0.91], ["The money is already on the table.", 0.8, 0.91]]),
 ("cold3", [["Now look at the boy's neck.", 0.7, 0.9], ["Nobody in this room is looking at that black spot.", 0.8, 0.91]]),
 ("cold4", [["By the last picture,", 0.2, 0.92], ["it will be on somebody else.", 0.7, 0.89], ["So who pays for this marriage?", 4.3, 0.87]]),
 # I. The Sale
 ("c1a", [["Start with the man who's selling.", 0.4, 0.93], ["He's an earl.", 0.4, 0.92], ["His foot is wrapped up, because he has gout.", 0.4, 0.94],
          ["One hand is on his heart.", 0.3, 0.93], ["The other is pointing at his family tree.", 0.4, 0.93], ["It grows out of William the Conqueror.", 1.0, 0.9]]),
 ("c1b", [["Now look out of his window.", 0.4, 0.93], ["That's his new house.", 0.4, 0.93], ["It isn't finished.", 0.4, 0.91], ["He's out of money.", 1.0, 0.87]]),
 ("c1c", [["The man in red has plenty.", 0.4, 0.93], ["He's a London merchant,", 0.2, 0.94], ["and he wants a lord in the family.", 0.5, 0.93],
          ["The gold is in front of the earl.", 0.3, 0.94], ["The empty bags are on the floor.", 0.9, 0.91]]),
 ("c1d", [["So this isn't really a wedding.", 0.4, 0.92], ["It's a sale.", 0.6, 0.87], ["And the goods are on the sofa.", 1.0, 0.88]]),
 ("c1e", [["Look at her.", 0.4, 0.92], ["She has threaded her ring onto a handkerchief,", 0.2, 0.94], ["and she's playing with it.", 0.5, 0.93],
          ["He has turned his back on her.", 0.3, 0.92], ["He's admiring himself in the mirror.", 0.6, 0.92],
          ["The only man who talks to her", 0.15, 0.93], ["is the lawyer.", 0.9, 0.88]]),
 ("c1f", [["Look down.", 0.4, 0.91], ["Two dogs,", 0.2, 0.92], ["chained together at the neck.", 1.0, 0.88]]),
 ("c1g", [["And that spot?", 0.5, 0.9], ["In these paintings, it means one thing.", 0.5, 0.92], ["Syphilis.", 0.8, 0.85], ["The English called it the French disease.", 0.4, 0.94],
          ["You caught it in bed,", 0.2, 0.92], ["and you brought it home.", 1.0, 0.88]]),
 ("c1h", [["Everything here has a price.", 0.4, 0.92], ["The title.", 0.3, 0.9], ["The daughter.", 0.3, 0.9], ["The son.", 0.6, 0.88], ["But nobody asks what the spot will cost.", 3.2, 0.87]]),
 # II. The Morning After
 ("c2a", [["The man who painted this didn't buy his wife.", 0.6, 0.92], ["He ran off with her.", 0.9, 0.88]]),
 ("c2b", [["William Hogarth was a printmaker.", 0.3, 0.95], ["Her father was a famous painter,", 0.2, 0.94], ["and a knight.", 0.4, 0.92], ["They married in secret,", 0.2, 0.93],
          ["and it took her father a long time to forgive them.", 0.7, 0.93], ["About fourteen years later,", 0.2, 0.94], ["Hogarth painted the other kind of marriage.", 1.0, 0.9]]),
 ("c2c", [["It's past noon.", 0.4, 0.92], ["She's stretching.", 0.3, 0.92], ["She has been up all night, playing cards,", 0.3, 0.94], ["and she looks very pleased with herself.", 0.9, 0.9]]),
 ("c2d", [["He's only just come home.", 0.5, 0.92], ["Look at his pocket.", 0.4, 0.92], ["There's a woman's cap in it,", 0.2, 0.93], ["and the dog has smelled it.", 0.8, 0.9]]),
 ("c2e", [["His sword is on the floor,", 0.2, 0.93], ["broken.", 0.5, 0.89], ["And the spot is still there.", 1.0, 0.87]]),
 ("c2f", [["Now look at the man walking out.", 0.4, 0.93], ["He runs their house.", 0.3, 0.93], ["His hand is full of bills.", 0.4, 0.92], ["Exactly one of them has been paid.", 1.0, 0.88]]),
 ("c2g", [["The first owner of these paintings kept an old description of them.", 0.3, 0.95], ["His family believed it was Hogarth's own.", 0.5, 0.94],
          ["It says this couple has nothing in common", 0.2, 0.92], ["but a house.", 3.2, 0.86]]),
 # III. The Girl
 ("c3a", [["Then Hogarth opens a door you were never meant to open.", 0.9, 0.9]]),
 ("c3b", [["This is a doctor's room.", 0.4, 0.93], ["There's a skull on the table,", 0.2, 0.93], ["and a skeleton in the cupboard.", 0.6, 0.92],
          ["The husband has come about the spot.", 0.5, 0.92], ["And he hasn't come alone.", 1.0, 0.87]]),
 ("c3c", [["Look how small she is.", 0.7, 0.88], ["Her skirt is far too long for her.", 0.4, 0.92], ["She's holding a handkerchief to her mouth.", 0.5, 0.92], ["She's a child.", 0.6, 0.86], ["And she's sick.", 1.1, 0.86]]),
 ("c3d", [["The National Gallery isn't certain she caught it from him.", 0.4, 0.94], ["But somebody seems to have sold her to him.", 1.1, 0.87]]),
 ("c3e", [["The woman with the knife is probably her mother.", 0.5, 0.93], ["She's furious.", 0.4, 0.91], ["But look at her chest.", 0.4, 0.92], ["Two faint letters.", 0.4, 0.91],
          ["That was the mark of a convicted prostitute.", 0.5, 0.93], ["And she has the spots, too.", 1.0, 0.88]]),
 ("c3f", [["So here is another parent,", 0.3, 0.92], ["and another sale.", 1.1, 0.86]]),
 ("c3g", [["Now look at him.", 0.5, 0.91], ["He's holding out a box of pills.", 0.4, 0.93], ["They're probably mercury,", 0.2, 0.93], ["and mercury could kill you before the disease did.", 0.6, 0.92],
          ["He isn't sorry.", 0.4, 0.89], ["He's complaining that they don't work.", 0.7, 0.91], ["And he's smiling.", 1.2, 0.84]]),
 ("c3h", [["You never see the girl again.", 0.5, 0.91], ["Hogarth doesn't say what happens to her.", 0.7, 0.91], ["You might think she's the one who pays.", 0.5, 0.92], ["She isn't the last.", 3.2, 0.86]]),
 # IV. The Ticket
 ("c4a", [["Do you remember the lawyer?", 0.6, 0.9], ["He has his feet up on her sofa.", 0.8, 0.9]]),
 ("c4b", [["The old earl is dead.", 0.4, 0.93], ["His son has the title now,", 0.2, 0.93], ["so she is a countess.", 0.5, 0.92], ["The crown is right there, over her bed.", 0.6, 0.93],
          ["Her husband is nowhere.", 0.9, 0.88]]),
 ("c4c", [["The lawyer is offering her a ticket to a masked ball.", 0.5, 0.93], ["Down in the corner,", 0.2, 0.93], ["a boy is laughing at a statue with horns.", 0.4, 0.92], ["Horns meant a husband whose wife was cheating.", 1.0, 0.91]]),
 ("c4d", [["But the thing that matters most here is tiny.", 0.5, 0.92], ["It's hanging from her chair.", 0.5, 0.92], ["A piece of red coral,", 0.3, 0.92], ["for a baby to chew on.", 1.1, 0.87]]),
 ("c4e", [["There's a child in this house.", 0.5, 0.89], ["You can look for it.", 0.4, 0.91], ["It isn't in the room.", 1.2, 0.87]]),
 ("c4f", [["After the ball, they rent a bed.", 0.4, 0.92], ["Their masks are still on the floor.", 0.4, 0.92], ["And her husband walks in.", 1.0, 0.87]]),
 ("c4g", [["You're too late for the fight.", 0.4, 0.92], ["There's blood on his shirt.", 0.4, 0.91], ["She's on her knees,", 0.2, 0.92], ["begging.", 0.5, 0.89],
          ["And the lawyer is climbing out of the window", 0.15, 0.92], ["in his nightshirt.", 1.0, 0.89]]),
 ("c4h", [["Behind the husband, there's a mirror.", 0.4, 0.92], ["It's the last one he'll ever have.", 0.7, 0.89], ["And the spot is still on his neck.", 1.0, 0.87]]),
 ("c4i", [["He pays with his life.", 0.4, 0.9], ["The lawyer will hang for it.", 0.6, 0.9], ["So that must be the end of the bill.", 3.2, 0.86]]),
 # V. The Last Bill
 ("c5a", [["She goes home to her father.", 0.6, 0.91], ["He's rich,", 0.2, 0.92], ["and there's one egg on the table.", 0.4, 0.92], ["The dog is so hungry that it's stealing the meat.", 0.9, 0.91]]),
 ("c5b", [["Look at the floor.", 0.4, 0.91], ["The paper has a gallows on it.", 0.4, 0.92], ["They've hanged the lawyer.", 0.6, 0.9], ["The bottle next to it is empty.", 0.7, 0.88], ["It was poison.", 1.1, 0.86]]),
 ("c5c", [["And there's her father,", 0.3, 0.92], ["the man who bought a lord.", 0.6, 0.91], ["He's holding her hand.", 1.0, 0.88], ["Look closer.", 0.6, 0.88], ["He's taking off her ring.", 1.2, 0.84]]),
 ("c5d", [["In England then, suicide was a crime,", 0.3, 0.94], ["and everything you owned went to the Crown.", 0.5, 0.93], ["So he's getting it back,", 0.3, 0.91], ["while she's still breathing.", 1.1, 0.86]]),
 ("c5e", [["Her husband has paid.", 0.4, 0.91], ["The lawyer has paid.", 0.4, 0.91], ["She has paid.", 0.7, 0.89], ["But there's one more person in this room.", 1.5, 0.87]]),
 ("c5f", [["Look at the child's cheek.", 2.0, 0.84]]),
 ("c5g", [["The same black spot.", 0.9, 0.86], ["Now look at the legs.", 0.5, 0.9], ["They're in braces.", 0.6, 0.89], ["This child was born with it.", 1.2, 0.85]]),
 ("c5h", [["The gold,", 0.2, 0.91], ["the title,", 0.2, 0.91], ["the contract:", 0.3, 0.91], ["it was all for this child.", 0.6, 0.9], ["It probably won't live.", 0.5, 0.89], ["The family tree stops here.", 1.1, 0.87]]),
 ("c5i", [["Hogarth knew about unwanted children.", 0.4, 0.93], ["In 1741, a home for abandoned babies opened in London,", 0.2, 0.95], ["and he was one of its governors.", 0.4, 0.94],
          ["He and his wife even fostered some of them.", 0.7, 0.92], ["But on the first night, there was a rule.", 0.5, 0.92], ["No baby with the *French pox.*", 1.0, 0.87]]),
 ("c5j", [["Even there,", 0.3, 0.9], ["a child born with this spot would have been turned away.", 1.3, 0.88]]),
 ("c5k", [["That old description has words for this child.", 0.4, 0.93], ["*The melancholy production of an unfortunate marriage.*", 1.2, 0.86]]),
 ("c5l", [["So go back to the table.", 0.6, 0.9], ["He's still pointing at his family.", 0.4, 0.92], ["The boy is still looking in the mirror.", 0.8, 0.9]]),
 ("c5m", [["Everyone here thinks somebody else will pay.", 0.7, 0.89], ["They're right.", 0.9, 0.86], ["Somebody will.", 0.7, 0.85], ["They just haven't been born yet.", 0.3, 0.82]]),
 # no "It hangs in…" line in long videos (Gigi, 29 Nov 2026): the painting alone with the music, then the end screen
]
SAY = {"1741": "seventeen forty-one"}
# Kokoro check only
IPA = {"Hogarth": "hˈoʊɡɑːɹθ", "Hogarth's": "hˈoʊɡɑːɹθs"}
CHIRP_IPA = {"Hogarth": "ˈhoʊɡɑːrθ", "Hogarth's": "ˈhoʊɡɑːrθs"}
CHIRP = {}
