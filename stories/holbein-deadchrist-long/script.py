"""The script for the long video of 24 Dec 2026 (imported by plan.py): [text, pause_after_s, speed_mult] per phrase.
Throughline: Holbein's Body of the Dead Christ in the Tomb (Kunstmuseum Basel, 1521-22), told as "the painting that could
ruin a man's faith". The idea (by ~60 s): every other image of the dead Christ already shows Easter coming; Holbein shows
the Saturday, God as a corpse and nothing else, and leaves you alone with it to decide if you still believe. Guided
looking (chapter I), the young painter and the friend who probably paid for it (II), the Reformation that smashed the
city's images and sent Holbein away (III), Dostoevsky, the believer who longed for faith, nearly fitting in front of it
in 1867 (IV), and the twist: he put the case against his own faith in his novel, and the case is this painting (V).
The payoff answers the title and closes on the face of the cold open.
Told as a secret, not a documentary (LONG.md step 3): "you" and the present tense in front of the painting; hedges where
the sources hedge (the commission, the river legend, the backdating)."""
L = [
 # cold open (≤ 25 s)
 ("cold1", [["This is God,", 0.3, 0.93], ["and he is starting to rot.", 0.9, 0.89]]),
 ("cold2", [["No angels.", 0.25, 0.95], ["No mother.", 0.25, 0.95], ["No light.", 0.4, 0.95], ["Just a dead man in a box of stone.", 0.8, 0.91]]),
 ("cold3", [["Centuries later,", 0.2, 0.95], ["a great writer stood before it", 0.2, 0.95], ["so long that his wife feared a seizure.", 0.8, 0.91]]),
 ("cold4", [["Then he wrote that a man's faith", 0.15, 0.95], ["might be ruined by looking at it.", 0.8, 0.91]]),
 ("cold5", [["So what does this picture show you", 0.15, 0.93], ["that a church never would?", 4.3, 0.89]]),   # the title's own moment, then chapter I
 # I. Look Closer
 ("c1a", [["Look at the shape first.", 0.3, 0.93], ["Two metres long,", 0.2, 0.95], ["and only a foot high.", 0.5, 0.93],
          ["The size of a man,", 0.2, 0.93], ["in a space the size of a coffin.", 0.6, 0.91],
          ["As far as the museum knows,", 0.15, 0.95], ["no painter had ever shown a tomb like it.", 1.0, 0.91]]),
 ("c1b", [["Now look at his face.", 0.4, 0.91], ["The eyes are half open,", 0.2, 0.93], ["rolled up,", 0.2, 0.93], ["looking at nothing.", 0.4, 0.91],
          ["The mouth hangs open.", 0.4, 0.93], ["Nobody has closed them.", 1.0, 0.89]]),
 ("c1c", [["Every other dead Christ you know is beautiful,", 0.2, 0.95],
          ["held by his mother and his friends,", 0.2, 0.95], ["and the light of Easter is already on him.", 1.0, 0.91]]),
 ("c1d", [["Here is the secret of this painting.", 0.5, 0.91], ["Holbein doesn't paint Easter.", 0.4, 0.91],
          ["He paints the day before.", 0.6, 0.89], ["God is dead,", 0.3, 0.91], ["and nothing has happened yet.", 0.6, 0.89],
          ["He leaves you alone with the body,", 0.2, 0.93], ["and lets you ask yourself", 0.15, 0.93], ["if this man is ever getting up.", 1.2, 0.87]]),
 ("c1e", [["Look at the skin.", 0.3, 0.93], ["Around the face, the hand and the feet,", 0.2, 0.95],
          ["it is turning green and grey.", 0.4, 0.91], ["The first colours of decay.", 1.0, 0.89]]),
 ("c1f", [["Follow the arm down to the hand.", 0.3, 0.93], ["There is the wound of the nail.", 0.3, 0.93],
          ["And the middle finger is stretched out,", 0.2, 0.93], ["over the edge of the slab,", 0.2, 0.93], ["towards you.", 1.0, 0.89]]),
 ("c1g", [["Now look at the feet.", 0.3, 0.93], ["They are stiff,", 0.2, 0.91], ["dark with the wound.", 0.6, 0.91],
          ["And on the wall above them,", 0.2, 0.95], ["Holbein painted his initials and a date:", 0.2, 0.95], ["1521.", 0.6, 0.91],
          ["Infrared and X-rays show that it first said 1522.", 0.4, 0.95],
          ["Nobody knows why.", 1.0, 0.89]]),
 ("c1h", [["There is a legend that his model", 0.15, 0.95], ["was a body pulled out of the Rhine.", 0.5, 0.93],
          ["An anatomical study in 2023 argued", 0.15, 0.95], ["that this man was never in the water.", 3.2, 0.89]]),
 # II. A Tomb in Basel
 ("c2a", [["Hans Holbein was a young painter from Augsburg,", 0.2, 0.95], ["working in Basel.", 0.6, 0.95],
          ["The famous scholar Erasmus", 0.15, 0.95], ["was living there,", 0.2, 0.95], ["and Holbein painted him.", 0.9, 0.91]]),
 ("c2b", [["The museum thinks the dead Christ", 0.15, 0.95], ["was probably paid for by Holbein's friend,", 0.15, 0.95],
          ["a young scholar called Bonifacius Amerbach.", 0.9, 0.91]]),
 ("c2c", [["On the sixteenth of December, 1521,", 0.2, 0.95],
          ["Amerbach borrowed a book from the monks' library:", 0.2, 0.95], ["an account of a pilgrimage to the Holy Land.", 0.6, 0.93],
          ["Perhaps he and Erasmus wanted to know", 0.15, 0.93], ["what a real tomb looked like.", 1.0, 0.89]]),
 ("c2d", [["What was it for?", 0.4, 0.93], ["Nobody knows.", 0.3, 0.93], ["The base of an altarpiece,", 0.2, 0.95],
          ["a picture on its own,", 0.2, 0.95], ["a panel for a tomb.", 0.6, 0.93],
          ["The body is the only thing that is certain.", 3.2, 0.89]]),
 # III. The Fire
 ("c3a", [["Holbein painted it just as the Reformation was breaking out.", 0.3, 0.95],
          ["Four years earlier,", 0.2, 0.95], ["Luther had challenged the Church with his theses.", 0.9, 0.91]]),
 ("c3b", [["In 1526,", 0.2, 0.95], ["Holbein left for England,", 0.2, 0.95],
          ["carrying a letter from Erasmus to a friend in London.", 0.6, 0.93],
          ["Two years later he came home to his family.", 0.9, 0.91]]),
 ("c3c", [["This is them.", 0.4, 0.91], ["His wife,", 0.2, 0.93], ["and their two eldest children.", 0.6, 0.93],
          ["Look at her eyes.", 0.4, 0.91], ["Nobody in this picture is smiling.", 1.0, 0.89]]),
 ("c3d", [["Then,", 0.2, 0.93], ["in February 1529,", 0.2, 0.95], ["Basel exploded.", 0.6, 0.91],
          ["Crowds broke into the churches", 0.15, 0.93], ["and smashed the images.", 0.6, 0.91],
          ["Several of Holbein's own paintings were destroyed or damaged.", 0.6, 0.95],
          ["A Last Supper from his workshop was broken to pieces", 0.15, 0.95], ["and glued back together.", 1.0, 0.89]]),
 ("c3e", [["The dead Christ survived.", 0.6, 0.89], ["Holbein didn't stay.", 0.4, 0.91],
          ["In 1532 he went back to London,", 0.2, 0.95], ["where he painted for Henry the Eighth.", 0.4, 0.93],
          ["His wife and children stayed behind in Basel.", 0.6, 0.91], ["He died in London in 1543.", 0.9, 0.91]]),
 ("c3f", [["His friend's family kept the painting.", 0.3, 0.95], ["In 1661,", 0.2, 0.95],
          ["the city of Basel bought their whole collection.", 0.6, 0.93],
          ["Today the Kunstmuseum Basel describes it as", 0.15, 0.95], ["*the realistic depiction of the body of an executed man.*", 3.2, 0.87]]),
 # IV. The Writer
 ("c4a", [["In December 1849,", 0.2, 0.95], ["a young writer stood before a firing squad", 0.15, 0.95], ["in St Petersburg.", 0.6, 0.93],
          ["At the last moment,", 0.2, 0.93], ["the tsar pardoned him.", 0.4, 0.93],
          ["Instead of death,", 0.2, 0.93], ["he got a labour camp in Siberia.", 0.9, 0.91]]),
 ("c4b", [["His name was Fyodor Dostoevsky.", 0.6, 0.91], ["From exile, he wrote to a friend", 0.15, 0.95],
          ["that he was *a child of unfaith and scepticism,*", 0.3, 0.91], ["and that his longing for faith", 0.15, 0.93],
          ["was all the stronger", 0.15, 0.93], ["*for the proofs I have against it.*", 1.0, 0.87]]),
 ("c4c", [["In the summer of 1867,", 0.2, 0.95], ["he and his young wife, Anna,", 0.2, 0.95],
          ["stopped in Basel for a single day.", 0.9, 0.91]]),
 ("c4d", [["Anna remembered that he stood before it", 0.15, 0.95], ["*as if stunned.*", 0.6, 0.87],
          ["She couldn't bear it,", 0.2, 0.93], ["so she walked through the other rooms.", 0.4, 0.93],
          ["When she came back,", 0.2, 0.93], ["fifteen or twenty minutes later,", 0.2, 0.95], ["he hadn't moved.", 1.0, 0.89]]),
 ("c4e", [["On his face she saw the dread", 0.15, 0.93], ["she knew from the first moments of his epileptic fits.", 0.6, 0.93],
          ["She took his arm", 0.2, 0.93], ["and sat him down on a bench.", 0.6, 0.93],
          ["He calmed down.", 0.3, 0.93], ["Then he insisted on going back.", 1.0, 0.89]]),
 ("c4f", [["In her diary,", 0.2, 0.95], ["she wrote that he climbed on a chair to see it closer,", 0.2, 0.95],
          ["and she was terrified they would have to pay a fine.", 0.6, 0.93],
          ["For her,", 0.2, 0.93], ["the painting was not beautiful at all.", 0.6, 0.91], ["For him,", 0.3, 0.91], ["it was a question.", 3.2, 0.87]]),
 # V. The Question
 ("c5a", [["A year later,", 0.2, 0.95], ["Dostoevsky put the painting into a novel:", 0.2, 0.95], ["*The Idiot.*", 0.9, 0.89]]),
 ("c5b", [["In a gloomy house,", 0.15, 0.95], ["a copy of the Holbein hangs over a door.", 0.6, 0.93],
          ["Its owner asks the hero if he believes in God.", 0.4, 0.93],
          ["Then he says:", 0.2, 0.93], ["*I like looking at that picture.*", 1.0, 0.87]]),
 ("c5c", [["And the hero cries out:", 0.4, 0.93], ["*Why, a man's faith might be ruined*", 0.15, 0.89],
          ["*by looking at that picture!*", 1.2, 0.87]]),
 ("c5d", [["Later,", 0.2, 0.93], ["a young man who is dying", 0.2, 0.93], ["describes the same painting.", 0.4, 0.93],
          ["He asks how the people who loved Jesus", 0.15, 0.95], ["could have looked at a body like this,", 0.2, 0.93],
          ["and still believed that he would rise again.", 0.9, 0.89]]),
 ("c5e", [["Here is the strange part.", 0.4, 0.91], ["Dostoevsky was a believer.", 0.4, 0.91],
          ["And he gave the strongest case against his own faith", 0.15, 0.95], ["to his characters.", 0.4, 0.93],
          ["The case is this painting.", 0.9, 0.89]]),
 ("c5f", [["His biographer writes that Dostoevsky sensed in Holbein", 0.15, 0.95], ["an impulse,", 0.2, 0.93], ["*so similar to his own,*", 0.2, 0.89],
          ["*to confront Christian faith*", 0.15, 0.89], ["*with everything that negated it.*", 1.2, 0.87]]),
 ("c5g", [["So why could this painting ruin a man's faith?", 0.6, 0.89],
          ["Because it takes away everything that makes believing easy.", 0.4, 0.93],
          ["No beauty.", 0.3, 0.91], ["No angels.", 0.3, 0.91], ["No sign of Sunday.", 0.6, 0.89],
          ["Only the evidence.", 1.0, 0.87]]),
 ("c5h", [["Dostoevsky had already given his answer,", 0.15, 0.95], ["in that letter from exile.", 0.4, 0.93],
          ["If anyone could prove to him that Christ was outside the truth,", 0.2, 0.95],
          ["he would rather stay with Christ", 0.2, 0.91], ["than with the truth.", 1.2, 0.87]]),
 ("c5i", [["Look at the face one last time.", 0.6, 0.91], ["Eyes half open.", 0.4, 0.89],
          ["Holbein never shows you if he gets up.", 0.6, 0.89], ["That part,", 0.3, 0.89], ["he leaves to you.", 0.3, 0.87]]),
 # no "It hangs in…" line in long videos (Gigi, 29 Nov 2026): the painting alone with the music, then the end screen
]
SAY = {"1521": "fifteen twenty-one", "1522": "fifteen twenty-two", "1526": "fifteen twenty-six",
       "1529": "fifteen twenty-nine", "1532": "fifteen thirty-two", "1543": "fifteen forty-three", "1661": "sixteen sixty-one",
       "1849": "eighteen forty-nine", "1867": "eighteen sixty-seven", "2023": "twenty twenty-three"}
# Kokoro check only
IPA = {"Holbein": "hˈoʊlbaɪn", "Holbein's": "hˈoʊlbaɪnz", "Augsburg": "ˈaʊksbʊɹk", "Basel": "bˈɑːzəl", "Erasmus": "ɪɹˈæzməs",
       "Bonifacius": "bˌɒnɪfˈɑːtsiʊs", "Amerbach": "ˈɑːmɚbɑːx", "Dostoevsky": "dˌɑːstəjˈɛfski", "Dostoevsky's": "dˌɑːstəjˈɛfskiz",
       "Fyodor": "fjˈɔːdɚ", "Kunstmuseum": "kˈʊnstmuzˌeɪʊm", "theses": "θˈiːsiːz"}
# the final voice (Chirp): every non-English name in its own language
CHIRP_IPA = {"Holbein": "ˈhɔlbaɪn", "Holbein's": "ˈhɔlbaɪns", "Augsburg": "ˈaʊksbʊʁk", "Basel": "ˈbaːzl̩",
             "Bonifacius": "boniˈfaːtsiʊs", "Amerbach": "ˈaːmɐbax", "Dostoevsky": "dəstɐˈjɛfskʲɪj", "Dostoevsky's": "dəstɐˈjɛfskʲɪjz",
             "Fyodor": "ˈfʲɵdər", "Kunstmuseum": "ˈkʊnstmuˌzeːʊm", "Erasmus": "eˈrasmʊs", "theses": "ˈθiːsiːz"}
CHIRP = {}
