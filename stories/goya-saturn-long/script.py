"""The script for the long video of 21 Dec 2026 (imported by plan.py): [text, pause_after_s, speed_mult] per phrase.
Throughline: Goya's Saturn Devouring His Son (Prado), one of the fourteen Black Paintings he put on the walls of his own
house and never named, signed or explained. The idea (by ~60 s): the monster is not enjoying it; Saturn eats his
children out of fear of being replaced, and his eyes show the shock of what he has become (a Prado guide's reading,
Guardian 2019). Goya painted this for no one, on the wall downstairs where, historians think, he ate. The turn (two
thirds in): the eyes you see are partly a restorer's: the murals were torn off the walls in the 1870s, and the glass
plates J. Laurent took before show a different gaze (Foradada, Público 2010; Fundación Goya: the eyes were repainted).
The payoff answers the title (why does the monster look afraid?) and closes on the face of the cold open.
Told as a secret, not a documentary (LONG.md step 3): "you" and the present tense in front of the painting; hedges where
the sources hedge (Leocadia, the room, the readings)."""
L = [
 # cold open (≤ 25 s)
 ("cold1", [["This god is eating his own son.", 1.0, 0.88]]),
 ("cold2", [["He has already bitten off the head.", 0.3, 0.9], ["Now he is starting on an arm.", 0.9, 0.88]]),
 ("cold3", [["Goya painted this on the wall of his own house,", 0.2, 0.92],
            ["in the room where, historians think,", 0.15, 0.92], ["he ate his meals.", 0.9, 0.88]]),
 ("cold4", [["He never signed it.", 0.3, 0.9], ["Never named it.", 0.3, 0.9], ["Never showed it to the world.", 0.9, 0.88]]),
 ("cold5", [["So why does the monster look so afraid?", 4.3, 0.88]]),   # the title's own moment, then chapter I
 # I. Look at His Eyes
 ("c1a", [["Stand in front of him.", 0.3, 0.92], ["The painting isn't big.", 0.2, 0.92], ["Not even five feet tall,", 0.2, 0.92],
          ["and almost all of it is shadow.", 0.9, 0.88]]),
 ("c1b", [["The myth is very old.", 0.3, 0.92], ["Saturn ruled the gods,", 0.2, 0.92],
          ["until he was told that one of his own children would overthrow him.", 0.4, 0.93],
          ["So he ate them,", 0.2, 0.9], ["one by one,", 0.2, 0.9], ["as they were born.", 0.9, 0.88]]),
 ("c1f", [["Now look at his eyes.", 0.4, 0.9],
          ["Wide open.", 0.3, 0.9], ["White all the way around.", 0.9, 0.88]]),
 ("c1g", [["A guide at the Prado", 0.15, 0.92], ["has never seen a visitor whose face didn't change here.", 0.5, 0.92],
          ["The guide sees in those mad eyes", 0.15, 0.9], ["*a kind of shock at his own monstrousness.*", 1.0, 0.84]]),
 ("c1h", [["Here is the secret of this painting.", 0.5, 0.9], ["The monster isn't enjoying it.", 0.5, 0.88],
          ["He is terrified of being replaced,", 0.2, 0.9], ["of growing old,", 0.2, 0.9], ["of losing everything.", 0.5, 0.9],
          ["And fear makes him eat", 0.15, 0.9], ["what he should protect.", 1.0, 0.86]]),
 ("c1c", [["Now look at his hands.", 0.4, 0.92], ["The fingers sink into the back,", 0.2, 0.92],
          ["as if the body might get away.", 0.9, 0.88]]),
 ("c1d", [["Now the blood.", 0.4, 0.9], ["It's the only bright colour in the whole picture.", 0.3, 0.92],
          ["Everything else is black,", 0.2, 0.92], ["grey,", 0.2, 0.9], ["and the colour of mud.", 0.9, 0.88]]),
 ("c1e", [["Almost two centuries earlier,", 0.2, 0.92], ["Rubens painted the same myth for the king of Spain.", 0.4, 0.93],
          ["His Saturn is an old god", 0.15, 0.92], ["biting into a baby's chest,", 0.3, 0.92],
          ["almost calmly.", 0.6, 0.88], ["Goya's Saturn has no calm left at all.", 1.0, 0.86]]),
 ("c1i", [["Goya never showed it to anyone outside his house.", 0.4, 0.9], ["He painted it on his own wall,", 0.2, 0.9],
          ["to look at every day.", 3.0, 0.86]]),
 # II. The House of the Deaf Man
 ("c2a", [["In February 1819,", 0.2, 0.92], ["Goya buys a farmhouse", 0.15, 0.92], ["on the edge of Madrid.", 0.4, 0.92],
          ["He is already seventy-two.", 0.9, 0.88]]),
 ("c2b", [["He has painted kings and queens.", 0.3, 0.92], ["He has painted the horrors of war.", 0.4, 0.92],
          ["And since an illness in his forties,", 0.2, 0.92], ["he has been completely deaf.", 0.9, 0.88]]),
 ("c2c", [["The house will go down in history", 0.15, 0.92], ["as the Quinta del Sordo:", 0.3, 0.9],
          ["the House of the Deaf Man.", 0.9, 0.88]]),
 ("c2d", [["He isn't alone there.", 0.3, 0.92], ["A woman named Leocadia lives with him,", 0.2, 0.92],
          ["forty-two years younger,", 0.2, 0.92], ["with her little daughter.", 0.4, 0.92],
          ["Housekeeper or lover?", 0.4, 0.9], ["Historians still argue.", 1.0, 0.88]]),
 ("c2e", [["At the end of that year,", 0.2, 0.92], ["Goya nearly dies.", 0.9, 0.86]]),
 ("c2f", [["When he recovers,", 0.2, 0.92], ["he paints himself in bed,", 0.2, 0.92], ["grey-faced,", 0.2, 0.9],
          ["clutching the sheet.", 0.3, 0.9], ["His doctor,", 0.15, 0.92], ["Arrieta,", 0.2, 0.9],
          ["holds him up,", 0.2, 0.9], ["and presses a glass to his lips.", 0.5, 0.9],
          ["Behind them,", 0.2, 0.9], ["in the dark,", 0.2, 0.9], ["faces are watching.", 1.0, 0.86]]),
 ("c2g", [["Along the bottom he writes his thanks to his friend,", 0.2, 0.92],
          ["who saved his life", 0.15, 0.9], ["*from an acute and dangerous illness,*", 0.3, 0.86],
          ["at seventy-three.", 1.0, 0.86]]),
 ("c2h", [["Then he goes back to the house,", 0.2, 0.92], ["and starts painting the walls.", 3.0, 0.86]]),
 # III. Fourteen Nightmares
 ("c3a", [["X-rays show that there were landscapes on those walls first.", 0.4, 0.93],
          ["Goya painted over them.", 0.9, 0.88]]),
 ("c3b", [["Fourteen pictures,", 0.2, 0.92], ["in oil,", 0.2, 0.92], ["straight onto the plaster", 0.15, 0.92],
          ["of two big rooms,", 0.2, 0.92], ["one downstairs,", 0.2, 0.92], ["one upstairs.", 0.9, 0.88]]),
 ("c3c", [["Downstairs,", 0.2, 0.92], ["a woman dressed in black", 0.15, 0.92],
          ["leans on what may be a grave.", 0.4, 0.9], ["She may be Leocadia.", 1.0, 0.88]]),
 ("c3d", [["Look at the next wall.", 0.4, 0.92], ["A huge black goat", 0.15, 0.92],
          ["preaches to a crowd of witches.", 0.9, 0.88]]),
 ("c3e", [["Two toothless old ghosts bend over a bowl of soup.", 1.0, 0.88]]),
 ("c3f", [["Upstairs,", 0.2, 0.92], ["two men beat each other with clubs.", 0.6, 0.9], ["And a dog.", 0.4, 0.88], ["Only its head shows", 0.15, 0.92],
          ["above a slope of earth,", 0.3, 0.9], ["looking up into an empty sky.", 1.0, 0.86]]),
 ("c3g", [["Saturn hung downstairs.", 0.3, 0.92], ["Tradition puts him on the wall facing the woman in black.", 0.9, 0.9]]),
 ("c3h", [["So imagine the table.", 0.4, 0.9], ["An old man who hears nothing,", 0.2, 0.9],
          ["eating his dinner,", 0.2, 0.9], ["in silence,", 0.3, 0.88], ["under this face.", 1.0, 0.86]]),
 ("c3i", [["He never gave the pictures titles.", 0.3, 0.92], ["Every name they have", 0.15, 0.92],
          ["was given by someone else.", 3.0, 0.86]]),
 # IV. The Eyes Are Not His
 ("c4a", [["In 1823,", 0.2, 0.92], ["French troops give Spain's king back his absolute power.", 0.4, 0.93],
          ["Goya gives the house to his grandson.", 0.3, 0.92], ["The next year,", 0.2, 0.92],
          ["he leaves for France.", 1.0, 0.88]]),
 ("c4b", [["The paintings stay on the walls,", 0.2, 0.92],
          ["for half a century,", 0.2, 0.9], ["while the house falls apart around them.", 1.0, 0.88]]),
 ("c4c", [["In 1873,", 0.2, 0.92], ["a baron buys the house:", 0.2, 0.92], ["Émile d'Erlanger.", 0.4, 0.9],
          ["He has the paintings taken off the walls,", 0.2, 0.92], ["by a restorer from the Prado.", 0.9, 0.88]]),
 ("c4d", [["The method is the cheapest one.", 0.4, 0.9], ["Glue cloth onto the paint,", 0.2, 0.92],
          ["and tear it off the wall.", 0.4, 0.9], ["It never takes all the paint with it.", 1.0, 0.86]]),
 ("c4e", [["But before the walls come down,", 0.2, 0.92], ["a photographer,", 0.15, 0.92], ["J. Laurent,", 0.2, 0.9],
          ["carries his camera into the house.", 1.0, 0.88]]),
 ("c4f", [["This is his Saturn,", 0.3, 0.9], ["still on the plaster.", 1.0, 0.86]]),
 ("c4g", [["Here is what nobody expects.", 0.5, 0.9], ["Where the paint was lost,", 0.2, 0.92],
          ["the restorer painted it back in.", 0.4, 0.9], ["Including the eyes.", 1.2, 0.84]]),
 ("c4h", [["A painter and historian who studied Laurent's glass plates", 0.15, 0.93],
          ["calls the restorer's eyes", 0.1, 0.9], ["uncertain and hesitant.", 0.5, 0.88],
          ["In the old photograph,", 0.2, 0.9], ["Goya's Saturn looks astonished,", 0.2, 0.9],
          ["straight into the eyes of whoever is looking.", 1.0, 0.86]]),
 ("c4i", [["The baron shows the paintings at the World's Fair in Paris,", 0.2, 0.93],
          ["in 1878.", 0.4, 0.9], ["Hardly anyone cares.", 0.6, 0.88], ["Three years later,", 0.2, 0.92],
          ["he gives them to Spain.", 3.0, 0.86]]),
 # V. I Am Still Learning
 ("c5a", [["In France,", 0.2, 0.92],
          ["close to eighty,", 0.2, 0.9], ["he draws an old man with a long white beard,", 0.2, 0.92],
          ["hunched over two walking sticks.", 0.6, 0.9], ["Above him,", 0.2, 0.9], ["he writes:", 0.3, 0.9],
          ["*I am still learning.*", 1.2, 0.84]]),
 ("c5b", [["He dies in Bordeaux,", 0.2, 0.92], ["in April 1828.", 0.4, 0.92],
          ["His paintings are still on the walls in Madrid,", 0.2, 0.9], ["without a single name.", 1.0, 0.86]]),
 ("c5c", [["So why does the monster look afraid?", 0.6, 0.88],
          ["Because the myth isn't about a god.", 0.4, 0.9], ["It's about what fear does to us.", 0.5, 0.88],
          ["A father so afraid of being replaced", 0.15, 0.9], ["that he eats his own future,", 0.4, 0.88],
          ["and understands it,", 0.2, 0.88], ["one mouthful too late.", 1.2, 0.84]]),
 ("c5d", [["Look at his eyes one more time.", 0.6, 0.88], ["Goya painted that face for no one.", 0.6, 0.88],
          ["And now,", 0.3, 0.88], ["nobody can look away.", 0.3, 0.84]]),
 # no "It hangs in…" line in long videos (Gigi, 29 Nov 2026): the painting alone with the music, then the end screen
]
SAY = {"1819": "eighteen nineteen", "1823": "eighteen twenty-three", "1873": "eighteen seventy-three",
       "1878": "eighteen seventy-eight", "1828": "eighteen twenty-eight", "J.": "Jay"}
# Kokoro check only (pipeline/pronounce.json already has Goya, Prado)
IPA = {"Leocadia": "lˌeɪoʊkˈɑːdiə", "Arrieta": "ˌɑːɹiˈeɪtə", "Quinta": "kˈiːntə", "Sordo": "sˈɔːɹdoʊ",
       "Erlanger": "ɛɹlɑːnʒˈeɪ", "d'Erlanger": "dɛɹlɑːnʒˈeɪ", "Laurent": "loʊɹˈɑːn", "Laurent's": "loʊɹˈɑːnz",
       "Émile": "eɪmˈiːl", "Goya's": "ɡˈɔɪəz", "Bordeaux": "bɔːɹdˈoʊ", "Rubens": "ɹˈuːbənz"}
# the final voice (Chirp): every non-English name in its own language
CHIRP_IPA = {"Goya": "ˈɡoja", "Goya's": "ˈɡojas", "Prado": "ˈpɾaðo", "Rubens": "ˈrybəns", "Leocadia": "leoˈkaðja",
             "Arrieta": "aˈrjeta", "Quinta": "ˈkinta", "Sordo": "ˈsoɾðo", "Émile": "eˈmil", "d'Erlanger": "dɛʁlɑ̃ˈʒe", "Erlanger": "ɛʁlɑ̃ˈʒe",
             "Laurent": "loˈʁɑ̃", "Laurent's": "loˈʁɑ̃z", "Bordeaux": "bɔʁˈdo"}
CHIRP = {}
