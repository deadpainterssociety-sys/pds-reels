"""The script for the long video of 26 Dec 2026 (E4 arm B, a 4–6-minute film; imported by plan.py): [text, pause_after_s, speed_mult].
Throughline: Leonardo's Lady with an Ermine (c. 1489–1491, Czartoryski Museum, National Museum in Kraków).
The one big question (cold open, answered only in chapter IV): what is she really holding?
The idea (by ~60 s, it deepens the question without answering it): this is a painting about being kept: a teenage girl kept
by the man who ruled Milan, and for five hundred years, powerful men who wanted to keep her picture.
Guided looking is the spine (her turned face, the listening, the hand, the ermine's claws, the black background).
The painter comes second and briefly. The human crack: Cecilia's own letter of 1498, the portrait "no longer like me".
The turn two thirds in: Hitler's lawyer hangs her in his office in the castle he ruled Poland from. The answer: the ermine is
the duke (his emblem, the Order of the Ermine), a pun on her name, a sign of purity, and the scans that show it was not
there at first. Close the circle on her eyes, looking past every man who kept her. Told as a secret, not a documentary."""
L = [
 # cold open (≤ 25 s)
 ("cold1", [["This is not a pet.", 1.0, 0.86]]),
 ("cold2", [["It's an ermine,", 0.2, 0.9], ["a wild weasel with sharp claws.", 0.6, 0.9],
            ["The girl holding it is about sixteen,", 0.2, 0.92], ["the young lover of the man who ruled Milan.", 0.9, 0.9]]),
 ("cold3", [["Leonardo da Vinci painted her.", 0.4, 0.9], ["Hitler's lawyer hung her on his wall.", 0.9, 0.88]]),
 ("cold4", [["So what is she *really* holding?", 4.3, 0.86]]),   # the title's own moment
 # I. Look at Her: the guided looking, then the idea
 ("c1a", [["Look at her face first.", 0.5, 0.9], ["She isn't looking at you.", 0.4, 0.9],
          ["She has turned away,", 0.2, 0.92], ["toward someone we cannot see,", 0.2, 0.92], ["as if they had just come in.", 1.0, 0.88]]),
 ("c1b", [["A poet at that court wrote", 0.15, 0.92], ["that she seems to be listening,", 0.2, 0.9], ["not speaking.", 1.0, 0.86]]),
 ("c1c", [["Now look at her hand.", 0.5, 0.9], ["Long fingers.", 0.3, 0.88], ["Every knuckle,", 0.2, 0.9], ["every nail.", 0.5, 0.88],
          ["It lies on the animal's back,", 0.2, 0.92], ["half a caress,", 0.2, 0.9], ["half a grip.", 1.0, 0.86]]),
 ("c1g", [["Here is what this painting is about.", 0.5, 0.9], ["Not beauty.", 0.4, 0.86], ["Being kept.", 0.8, 0.84],
          ["A girl kept by the most powerful man in Milan.", 0.4, 0.9],
          ["And after her,", 0.2, 0.92], ["five hundred years of powerful men", 0.15, 0.9], ["who wanted to keep her picture.", 1.2, 0.86]]),
 ("c1d", [["Now look at the ermine.", 0.5, 0.9], ["It turns the same way she does.", 0.3, 0.92],
          ["The same alert head.", 0.4, 0.9], ["And its paw is on her sleeve,", 0.2, 0.92], ["claws out.", 1.0, 0.84]]),
 ("c1e", [["No lady at court kept a weasel as a pet.", 0.4, 0.92], ["So it is not here to be cuddled.", 0.4, 0.9],
          ["It is here to say something.", 3.0, 0.86]]),
 # II. The Duke's Girl: the painter, briefly; the history as a reveal; the human crack
 ("c2a", [["Around 1490,", 0.2, 0.92], ["Leonardo was working in Milan", 0.15, 0.92], ["for the man who ruled it,", 0.2, 0.92],
          ["Ludovico Sforza.", 0.5, 0.88], ["And Ludovico asked him for a portrait", 0.15, 0.92], ["of his young lover.", 1.0, 0.88]]),
 ("c2b", [["Her name was Cecilia Gallerani.", 0.5, 0.88], ["She spoke Latin.", 0.3, 0.9], ["She wrote poems.", 0.4, 0.9],
          ["Not one of them has survived.", 1.0, 0.86]]),
 ("c2c", [["But Ludovico was promised to a princess.", 0.4, 0.9], ["In January 1491,", 0.2, 0.92], ["he married her.", 0.5, 0.88],
          ["That same year,", 0.2, 0.92], ["Cecilia gave birth to his son.", 0.5, 0.9],
          ["And she and the baby were sent away from court.", 1.0, 0.86]]),
 ("c2d", [["Seven years later,", 0.2, 0.92], ["a letter came for her.", 0.4, 0.9], ["It was from Isabella d'Este,", 0.2, 0.9],
          ["the sister of Ludovico's wife.", 0.6, 0.88], ["She wanted to borrow the portrait,", 0.2, 0.92],
          ["to compare Leonardo with another painter.", 1.0, 0.9]]),
 ("c2e", [["Cecilia sent it.", 0.4, 0.9], ["But she warned her,", 0.2, 0.92], ["it was painted when I was still", 0.1, 0.88],
          ["at so young and imperfect an age.", 0.5, 0.86], ["Since then,", 0.2, 0.9], ["I have changed altogether.", 1.0, 0.86]]),
 ("c2f", [["She was about twenty-five.", 3.0, 0.84]]),
 # III. Hitler's Lawyer: the turn
 ("c3a", [["Around 1800,", 0.2, 0.92], ["a young Polish prince bought her in Italy,", 0.2, 0.92], ["and took her home to his mother.", 1.0, 0.9]]),
 ("c3a2", [["Now look behind her.", 0.5, 0.9], ["That black is not Leonardo's.", 0.4, 0.88],
          ["His background was lighter.", 0.3, 0.92], ["A later hand painted over it.", 0.5, 0.88], ["And someone wrote a name on her in gold,", 0.2, 0.92], ["up in the corner.", 0.4, 0.9], ["The wrong woman's name.", 1.0, 0.86]]),
 ("c3b", [["Then came the war.", 0.5, 0.88], ["In 1939,", 0.2, 0.92], ["the family hid her.", 0.4, 0.9], ["The Germans found her anyway.", 0.5, 0.88],
          ["The Gestapo marked her for Hitler's own museum.", 1.0, 0.88]]),
 ("c3c", [["But another man wanted her more.", 0.5, 0.88], ["Hans Frank.", 0.4, 0.86], ["Hitler's personal lawyer,", 0.2, 0.9],
          ["now the governor of occupied Poland.", 1.0, 0.88]]),
 ("c3d", [["He had her hung in his office,", 0.2, 0.92], ["in the royal castle of Kraków.", 1.0, 0.88]]),
 ("c3e", [["From that castle,", 0.2, 0.92], ["he ruled over the murder of hundreds of thousands of Polish civilians,", 0.2, 0.92],
          ["and the deportation and murder of Poland's Jews.", 0.8, 0.88], ["The girl on his wall kept looking away.", 1.2, 0.84]]),
 ("c3f", [["When the war was lost,", 0.2, 0.92], ["Frank took her with him to Bavaria.", 0.5, 0.9],
          ["In 1946,", 0.2, 0.92], ["the Monuments Men brought her home to Kraków.", 0.5, 0.9],
          ["That October,", 0.2, 0.92], ["Frank was executed at Nuremberg.", 3.0, 0.86]]),
 # IV. What She Holds: the answer and the circle back
 ("c4a", [["So what is she holding?", 0.6, 0.88], ["Look at the ermine one more time.", 1.0, 0.88]]),
 ("c4b", [["In 1488,", 0.2, 0.92], ["the King of Naples made Ludovico a knight of the Order of the Ermine.", 0.4, 0.92],
          ["After that,", 0.2, 0.92], ["he was called the white ermine.", 1.0, 0.86]]),
 ("c4c", [["So the animal in her arms is,", 0.2, 0.9], ["most likely,", 0.3, 0.88], ["him.", 1.2, 0.82]]),
 ("c4d", [["There is more.", 0.4, 0.88], ["The Greek word for this animal sounds like the start of her name.", 0.4, 0.92],
          ["Gallerani.", 0.6, 0.86], ["And the white ermine was a sign of purity.", 1.0, 0.9]]),
 ("c4e", [["A sign of purity,", 0.2, 0.9], ["in the arms of the duke's young lover.", 1.0, 0.86]]),
 ("c4f", [["And it was not there at first.", 0.5, 0.88], ["In 2014,", 0.2, 0.92], ["a French scientist scanned the paint,", 0.15, 0.92],
          ["layer by layer.", 0.4, 0.9], ["His scans suggest", 0.15, 0.92], ["a first portrait with no animal at all.", 0.4, 0.9],
          ["Then a thinner,", 0.15, 0.9], ["grey one.", 0.4, 0.88], ["Then this.", 0.6, 0.86], ["Big,", 0.2, 0.88], ["white,", 0.2, 0.88],
          ["holding on.", 1.0, 0.84]]),
 ("c4g", [["She is holding the man who kept her.", 0.5, 0.86], ["The man who sent her away.", 1.2, 0.84]]),
 ("c4h", [["Look at her eyes one last time.", 0.6, 0.88], ["Five hundred years of men", 0.15, 0.9], ["who wanted to keep her.", 0.6, 0.88],
          ["She has never looked at one of them.", 0.3, 0.82]]),
 # no "It hangs in…" line in long videos (Gigi, 29 Nov 2026): the painting alone with the music, then the end screen
]
SAY = {"1490": "fourteen ninety", "1491": "fourteen ninety-one", "1800": "eighteen hundred", "1939": "nineteen thirty-nine",
       "1946": "nineteen forty-six", "1488": "fourteen eighty-eight", "2014": "twenty fourteen"}
IPA = {"Gallerani": "ɡˌæləɹˈɑːni", "Ludovico": "lˌuːdəvˈiːkoʊ", "Ludovico's": "lˌuːdəvˈiːkoʊz", "Sforza": "sfˈɔːɹtsə",
       "Cecilia": "tʃətʃˈiːljə", "d'Este": "dˈɛsteɪ", "Isabella": "ˌɪzəbˈɛlə", "Kraków": "kɹˈækaʊ", "Leonardo": "lˌiːənˈɑːɹdoʊ"}
CHIRP_IPA = {"Gallerani": "ɡalleˈrani", "Ludovico": "ludoˈviko", "Ludovico's": "ludoˈvikos", "Sforza": "ˈsfɔrtsa",
             "Cecilia": "tʃeˈtʃilja", "d'Este": "ˈdɛste", "Kraków": "ˈkrakuf",
             "Isabella": "izaˈbɛlla", "Leonardo": "leoˈnardo"}
CHIRP = {}
