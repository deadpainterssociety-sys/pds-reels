"""The script for the long video of 5 Dec 2026 (E4 arm B, a 4–6-minute film; imported by plan.py): [text, pause_after_s, speed_mult].
Throughline: Ludwik Stasiak's Allegory of Satan (Lord of the World), National Museum in Kraków, c. 1900. The idea (by ~60 s):
this devil doesn't rule the world with fire but with money, and everyone at his feet has taken it. Guided looking is the
spine (his face, the coin, the chain, the throne on a box of coins, then the skulls in their hats). The turn (two thirds
in): the museum's own catalogue calls his staff a crosier and names the little golden head on top: Stańczyk, the royal
jester who told kings the truth, whom Stasiak's teacher Matejko had made Poland's most famous jester. The payoff answers
the cold open's question: the devil is showing him off. Told as a secret, not a documentary (LONG.md step 3).
Our own angle and order (not Etternitum's or Inspiraggio's): the coin, the box of coins, the hats, the jester."""
L = [
 # cold open (≤ 25 s)
 ("cold1", [["The devil is smiling at *you.*", 1.0, 0.86]]),
 ("cold2", [["No fire.", 0.3, 0.92], ["No monster.", 0.4, 0.92], ["Just a cheerful young man", 0.15, 0.93],
            ["on a throne in the clouds.", 0.9, 0.9]]),
 ("cold3", [["In his hand,", 0.15, 0.93], ["a gold coin.", 0.4, 0.9], ["At his feet,", 0.15, 0.93],
            ["the skulls of a king and a knight.", 0.9, 0.9]]),
 ("cold4", [["And on top of his staff,", 0.2, 0.93], ["a tiny golden head:", 0.3, 0.92],
            ["the most famous jester in Polish history.", 0.9, 0.9]]),
 ("cold5", [["What is the devil doing with *him?*", 4.3, 0.88]]),   # the title's own moment, then chapter I (Gigi, 29 Nov)
 # I. Lord of the World: the idea, then the guided looking from his face down to what he sits on
 ("c1a", [["Stand where the painter put you,", 0.2, 0.93], ["down at the bottom of the picture.", 0.4, 0.93],
          ["You are looking up at him.", 1.0, 0.9]]),
 ("c1b", [["The canvas is two metres tall.", 0.4, 0.94], ["And it has a second title,", 0.2, 0.93],
          ["which tells you who he thinks he is:", 0.3, 0.93], ["*Lord of the World.*", 1.0, 0.86]]),
 ("c1i", [["Here is the secret of this painting.", 0.5, 0.92], ["This devil doesn't rule the world with fire.", 0.3, 0.92],
          ["He rules it with money.", 0.6, 0.88], ["And down here,", 0.2, 0.92], ["everyone has taken it.", 1.2, 0.86]]),
 ("c1c", [["Look at his face.", 0.5, 0.9], ["Rosy cheeks.", 0.3, 0.92], ["White teeth.", 0.3, 0.92],
          ["He looks like the nicest young man in town.", 0.5, 0.92], ["That is the problem.", 1.0, 0.86]]),
 ("c1d", [["Now look at his hand.", 0.4, 0.9], ["One gold coin,", 0.2, 0.92], ["held up between his fingers,", 0.3, 0.93],
          ["the way you show a dog a treat.", 1.0, 0.88]]),
 ("c1e", [["Look at his chest.", 0.4, 0.9], ["A heavy gold chain,", 0.2, 0.92], ["with a medallion,", 0.2, 0.92],
          ["like a mayor's.", 0.8, 0.9]]),
 ("c1f", [["Only the wings give him away.", 0.4, 0.9], ["Bat wings,", 0.2, 0.92], ["spread wide behind the throne.", 1.0, 0.9]]),
 ("c1g", [["Now look at what he sits on.", 0.5, 0.9], ["Lions' heads on the arms of the throne.", 0.4, 0.93],
          ["And under him,", 0.2, 0.92], ["a box covered in gold coins.", 0.6, 0.9], ["His throne stands on money.", 3.0, 0.86]]),
 # II. Now Look Down: the skulls, from the grand to the plain
 ("c2a", [["Now look down.", 0.6, 0.88], ["The clouds at his feet are full of skulls.", 1.0, 0.9]]),
 ("c2b", [["Look at what they came with.", 0.6, 0.9], ["A knight,", 0.2, 0.92], ["still in his helmet,", 0.2, 0.92],
          ["his armour sliding off his bones.", 0.9, 0.9]]),
 ("c2c", [["A fur cap,", 0.2, 0.92], ["and a red hat with a white plume:", 0.3, 0.93], ["the feathered hats of the rich.", 0.9, 0.9]]),
 ("c2d", [["A king.", 0.4, 0.88], ["His crown has slipped down", 0.15, 0.92], ["over his empty eyes.", 1.0, 0.88]]),
 ("c2e", [["On the other side,", 0.2, 0.93], ["a soldier's cap with a red cockade.", 0.4, 0.93],
          ["And plain felt hats,", 0.2, 0.92], ["with no feathers at all.", 0.9, 0.9]]),
 ("c2f", [["And between them,", 0.2, 0.93], ["a few gold coins,", 0.2, 0.92], ["dropped in the clouds like loose change.", 1.0, 0.9]]),
 ("c2g", [["King,", 0.3, 0.9], ["knight,", 0.3, 0.9], ["soldier,", 0.3, 0.9], ["nobody.", 0.6, 0.88],
          ["He paid every one of them.", 0.4, 0.9], ["And here they all are.", 1.2, 0.86]]),
 ("c2h", [["That is what Lord of the World means.", 0.4, 0.9], ["Not the owner of the land.", 0.3, 0.9],
          ["The owner of the people on it.", 3.0, 0.86]]),
 # III. The Jester: the painter (briefly), the history as a reveal, the twist
 ("c3a", [["The man who painted this", 0.15, 0.93], ["was not a painter of devils.", 0.9, 0.9]]),
 ("c3b", [["Ludwik Stasiak came from Bochnia,", 0.2, 0.93], ["a salt-mining town near Kraków,", 0.2, 0.93],
          ["where his father worked in the mine.", 0.6, 0.92], ["He studied under Jan Matejko,", 0.2, 0.93],
          ["the great painter of Poland's past,", 0.3, 0.93], ["and he painted peasants,", 0.2, 0.92], ["pilgrims,", 0.2, 0.92],
          ["and the Virgin Mary.", 0.8, 0.9]]),
 ("c3c", [["In 1898,", 0.2, 0.93], ["he even set up a press in his home town", 0.15, 0.94], ["to print Polish religious pictures.", 0.6, 0.92],
          ["And around 1900,", 0.2, 0.92], ["the same man painted this.", 1.2, 0.86]]),
 ("c3d", [["In 1900,", 0.2, 0.93], ["there was no Poland on the map.", 0.4, 0.9], ["Kraków and Bochnia belonged to Austria.", 0.4, 0.93],
          ["The country lived on as a memory.", 0.9, 0.9]]),
 ("c3e", [["And one of its favourite memories was a jester.", 0.5, 0.92], ["Stańczyk served Polish kings", 0.15, 0.93],
          ["five hundred years ago.", 0.3, 0.92], ["He was famous for telling them the truths", 0.15, 0.93], ["nobody else dared to say.", 1.0, 0.88]]),
 ("c3f", [["Matejko painted him in 1862.", 0.4, 0.93], ["Behind him, the court is dancing at a royal ball.", 0.3, 0.93],
          ["Only the jester sits alone,", 0.2, 0.92], ["because he knows a city has been lost.", 1.0, 0.88]]),
 ("c3g", [["Now look up,", 0.3, 0.9], ["to the top of the devil's staff.", 0.6, 0.92], ["The museum's catalogue calls it a crosier,", 0.2, 0.93],
          ["a bishop's staff.", 0.5, 0.9], ["And it names the little golden head on top:", 0.3, 0.92], ["Stańczyk.", 1.2, 0.84]]),
 ("c3h", [["The man who told kings the truth", 0.2, 0.92], ["is now an ornament on the devil's stick.", 3.0, 0.86]]),
 # IV. The Coin: the human crack, the museum, the answer, the circle back to the smile
 ("c4a", [["Stasiak left no explanation that we know of.", 0.5, 0.92], ["After 1901,", 0.2, 0.93], ["he painted less and wrote more:", 0.3, 0.93],
          ["novels,", 0.2, 0.92], ["and angry polemics.", 0.8, 0.9]]),
 ("c4b", [["For years,", 0.2, 0.93], ["he wrote book after book to prove", 0.15, 0.94], ["that the sculptor of Kraków's great altar,", 0.2, 0.93],
          ["Veit Stoss,", 0.2, 0.92], ["was a Pole and not a German.", 0.5, 0.92], ["One critic called his attacks insulting.", 0.4, 0.92],
          ["He kept writing.", 1.0, 0.86]]),
 ("c4c", [["Today his devil belongs to the National Museum in Kraków.", 0.4, 0.93], ["When it travels,", 0.2, 0.92],
          ["it goes to exhibitions with names like *Fear,*", 0.2, 0.92], ["and *Magic and Witchcraft in Poland.*", 1.0, 0.9]]),
 ("c4d", [["So what is the devil doing with the jester?", 0.6, 0.9], ["Showing him off.", 1.0, 0.86]]),
 ("c4e", [["Kings fall.", 0.3, 0.9], ["Knights fall.", 0.4, 0.9], ["But the one man allowed to laugh at power", 0.15, 0.92],
          ["has been bought,", 0.3, 0.9], ["and turned into a decoration.", 1.0, 0.86]]),
 ("c4f", [["This devil doesn't rule the world with fire.", 0.3, 0.92], ["He rules it with a coin,", 0.2, 0.9], ["and a smile.", 1.2, 0.86]]),
 ("c4g", [["Look at him one last time.", 0.5, 0.9], ["The rosy cheeks.", 0.3, 0.9], ["The coin,", 0.2, 0.9], ["held out to *you.*", 0.8, 0.86],
          ["He is still waiting", 0.2, 0.9], ["to see if you'll take it.", 0.3, 0.86]]),
 # no "It hangs in…" line in long videos (Gigi, 29 Nov 2026): the painting alone with the music, then the end screen
]
SAY = {"1898": "eighteen ninety-eight", "1900": "nineteen hundred", "1901": "nineteen oh one", "1862": "eighteen sixty-two"}
IPA = {"Stasiak": "stˈɑːʃæk", "Stańczyk": "stˈɑːɲtʃɪk", "Bochnia": "bˈɔxɲə", "Kraków": "kɹˈækaʊ", "Kraków's": "kɹˈækaʊz",
       "Matejko": "mətˈeɪkoʊ", "Ludwik": "lˈuːdvɪk", "Stoss": "stˈɔs", "Veit": "fˈaɪt"}
CHIRP = {"Stasiak": "Stah-shak", "Stańczyk": "Stahn-chik", "Bochnia": "Boh-nyah", "Matejko": "Mah-tay-ko", "Ludwik": "Lood-vik"}
