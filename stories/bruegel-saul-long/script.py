"""The script for the long video of 12 Dec 2026 (E4 arm B, a 4–6-minute film; imported by plan.py): [text, pause_after_s, speed_mult].
Throughline: Pieter Bruegel the Elder's Suicide of Saul (1562, Kunsthistorisches Museum, Vienna). The idea (by ~60 s): a king
is killing himself in this painting, and the painter made sure you would miss him; the end of a proud man's world is a speck,
and the world marches on. Guided looking is the spine (the 'dinosaurs', the army, the pass, then down to the ledge, the crown,
the sword, the stone that names him). History only as a reveal: the night before, Saul went to a witch and heard he would die
(1 Samuel 28); the old reading of Saul as pride (Dante's Purgatorio XII, the KHM's 'punished pride'), the same year's Fall of
the Rebel Angels. The human crack: Van Mander's story of the drawings Bruegel had burned. The turn two thirds in: the king
knew, and marched anyway. Coda: the panel probably belonged to Rubens; today people look for dinosaurs, and the army still
marches past him. Told as a secret, not a documentary (LONG.md step 3). Our own order and sources, not Decoded Art's."""
L = [
 # cold open (≤ 25 s)
 ("cold1", [["A king is killing himself in this painting.", 1.0, 0.86]]),
 ("cold2", [["Most people never find him.", 0.4, 0.9], ["They are too busy looking for *dinosaurs.*", 0.9, 0.9]]),
 ("cold3", [["The painter put him in a corner,", 0.2, 0.92], ["no bigger than your thumb.", 0.9, 0.88]]),
 ("cold4", [["So why would anyone paint a king's death", 0.15, 0.92], ["so that *nobody* sees it?", 4.3, 0.88]]),   # the title's own moment
 # I. Not Dinosaurs: the bait, settled; the idea
 ("c1a", [["Start where everyone starts.", 0.4, 0.92], ["In the middle of the hills,", 0.2, 0.93],
          ["an army is marching through a pass.", 0.4, 0.93], ["And above the soldiers,", 0.2, 0.92],
          ["a few strange animals.", 0.4, 0.92], ["Long necks.", 0.3, 0.9], ["Tiny heads.", 0.9, 0.9]]),
 ("c1b", [["Online, people call them dinosaurs,", 0.2, 0.93], ["and call the painting proof.", 0.5, 0.92],
          ["It was painted in 1562.", 0.4, 0.92], ["The word dinosaur was invented in 1842.", 1.0, 0.9]]),
 ("c1c", [["They are most likely camels,", 0.3, 0.9], ["painted, it seems,", 0.15, 0.93], ["with no real camel to copy.", 1.0, 0.9]]),
 ("c1d", [["But the camels are a trap.", 0.5, 0.88], ["While you stare at them,", 0.2, 0.92], ["you miss the only thing", 0.15, 0.92],
          ["the title is about.", 1.0, 0.88]]),
 ("c1i", [["Here is the secret of this painting.", 0.5, 0.92], ["It shows the death of a king.", 0.4, 0.9],
          ["And the painter pushed it into a corner.", 0.5, 0.9], ["Not by accident.", 0.4, 0.88],
          ["That is the point.", 3.0, 0.86]]),
 # II. Look Left: the guided looking, from the grand to the ledge
 ("c2a", [["Look at how big this world is.", 0.4, 0.92], ["Mountains,", 0.2, 0.92], ["a river winding into the distance,", 0.2, 0.93],
          ["a town on fire,", 0.2, 0.92], ["a castle on a cliff.", 1.0, 0.9]]),
 ("c2b", [["And yet the whole panel", 0.15, 0.93], ["is barely half a metre wide.", 1.0, 0.9]]),
 ("c2c", [["Now look at the army.", 0.4, 0.9], ["Thousands of tiny men,", 0.2, 0.92], ["a forest of spears,", 0.2, 0.92],
          ["pouring through the pass like water.", 0.5, 0.92], ["And not one of them", 0.15, 0.9], ["is looking at the king.", 1.0, 0.88]]),
 ("c2d", [["Now look left.", 0.6, 0.88], ["On a rocky ledge,", 0.2, 0.92], ["away from all of it,", 0.4, 0.92], ["two men.", 1.0, 0.88]]),
 ("c2e", [["One of them wears a crown.", 0.6, 0.88], ["He lies on his back,", 0.2, 0.92], ["a sword right through him.", 1.2, 0.84]]),
 ("c2f", [["This is Saul,", 0.2, 0.9], ["the first king of Israel.", 0.5, 0.92], ["The Bible says the battle went against him.", 0.3, 0.93],
          ["His sons were already dead.", 0.4, 0.9], ["Archers had wounded him.", 0.6, 0.9]]),
 ("c2g", [["He begged the man who carried his armour", 0.15, 0.93], ["to kill him,", 0.3, 0.92],
          ["before the enemy could take him alive.", 0.5, 0.92], ["The man was too afraid.", 0.6, 0.88],
          ["So Saul fell on his own sword.", 1.0, 0.86]]),
 ("c2h", [["Look beside him.", 0.4, 0.9], ["A man in red,", 0.2, 0.92], ["with a sword through his own body.", 0.5, 0.9],
          ["The armour-bearer saw his king die,", 0.2, 0.92], ["and did the same.", 1.0, 0.86]]),
 ("c2i", [["And at the bottom,", 0.2, 0.92], ["on a stone,", 0.3, 0.92], ["the painter left a note for you:", 0.3, 0.92],
          ["*Saul,* chapter 31.", 0.5, 0.88], ["And his own name,", 0.2, 0.92], ["Bruegel,", 0.3, 0.9], ["1562.", 1.0, 0.88]]),
 ("c2j", [["He tells you exactly where to look.", 0.4, 0.9], ["And then he makes it almost impossible to see.", 3.0, 0.86]]),
 # III. The Witch: the history as a reveal, the turn
 ("c3a", [["Here is what the Bible says", 0.15, 0.93], ["happened the night before.", 0.9, 0.9]]),
 ("c3b", [["Saul was terrified of the army in front of him.", 0.4, 0.92], ["He asked God what to do,", 0.2, 0.92],
          ["and God did not answer.", 1.0, 0.86]]),
 ("c3c", [["So the king put on a disguise,", 0.2, 0.92], ["and went in the dark", 0.15, 0.92], ["to a woman in a village called Endor.", 0.4, 0.93],
          ["A witch.", 0.6, 0.86], ["He asked her to call up the ghost of the prophet Samuel.", 1.0, 0.9]]),
 ("c3d", [["And the ghost came.", 0.6, 0.86], ["It told him that tomorrow,", 0.2, 0.92],
          ["he and his sons would be with the dead.", 1.2, 0.84]]),
 ("c3e", [["He knew.", 0.6, 0.84], ["And in the morning,", 0.2, 0.9], ["he marched into battle anyway.", 1.2, 0.86]]),
 ("c3f", [["Saul's story had long been read", 0.15, 0.92], ["as a warning against pride.", 0.5, 0.9],
          ["Dante pictured him carved into the floor of Purgatory,", 0.2, 0.93], ["among the proud,", 0.3, 0.9],
          ["dead on his own sword.", 1.0, 0.88]]),
 ("c3g", [["And in the same year as this panel,", 0.2, 0.93], ["Bruegel painted angels", 0.15, 0.92],
          ["thrown out of heaven for their pride,", 0.3, 0.92], ["turning into monsters as they fall.", 1.0, 0.9]]),
 ("c3h", [["The museum that owns this panel", 0.15, 0.93], ["lists what it might mean:", 0.4, 0.92], ["punished pride,", 0.3, 0.9],
          ["the foolishness of the world,", 0.3, 0.9], ["vanity.", 1.0, 0.86]]),
 ("c3i", [["A proud king, a whole army, a prophecy of death.", 0.5, 0.9], ["And Bruegel paints it", 0.15, 0.92],
          ["the way a mountain would see it.", 3.0, 0.86]]),
 # IV. The Speck: the human crack, the owner, the answer, the circle back
 ("c4a", [["Bruegel himself died seven years later,", 0.2, 0.92], ["at around forty.", 0.6, 0.9],
          ["His first biographer tells a strange story.", 0.4, 0.92], ["Before he died,", 0.2, 0.92],
          ["he asked his wife to destroy some of his drawings,", 0.3, 0.93], ["afraid she would suffer because of them.", 1.0, 0.88]]),
 ("c4b", [["Nobody knows exactly what they showed.", 0.4, 0.9], ["They are gone.", 1.0, 0.86]]),
 ("c4c", [["This little panel survived.", 0.4, 0.92], ["It seems to have belonged to Rubens,", 0.2, 0.92],
          ["the great painter of the next century.", 0.5, 0.92], ["By the 1780s,", 0.2, 0.92], ["it hung in the emperor's gallery in Vienna.", 1.0, 0.9]]),
 ("c4d", [["So why paint a king's death so that nobody sees it?", 0.6, 0.9],
          ["Because that is how a king's death looks", 0.15, 0.9], ["from anywhere but the ledge.", 1.2, 0.86]]),
 ("c4e", [["The world does not stop.", 0.4, 0.9], ["The army keeps marching.", 0.4, 0.9], ["The town keeps burning.", 1.0, 0.88]]),
 ("c4f", [["Look at him one last time.", 0.5, 0.9], ["The crown.", 0.3, 0.88], ["The sword.", 0.6, 0.88],
          ["Four and a half centuries later,", 0.2, 0.92], ["people still look at this painting", 0.15, 0.92], ["and hunt for dinosaurs.", 0.8, 0.88],
          ["And the king is still dying in the corner,", 0.3, 0.86], ["where nobody looks.", 0.3, 0.84]]),
 # no "It hangs in…" line in long videos (Gigi, 29 Nov 2026): the painting alone with the music, then the end screen
]
SAY = {"1562": "fifteen sixty-two", "1842": "eighteen forty-two", "31": "thirty-one", "1780s": "seventeen eighties"}
IPA = {"Bruegel": "bɹˈɔɪɡəl", "Bruegel's": "bɹˈɔɪɡəlz", "Endor": "ˈɛndɔːɹ", "Rubens": "ɹˈuːbənz", "Dante": "dˈɑːnteɪ"}
CHIRP_IPA = {"Endor": "ˈɛndɔːr", "Bruegel": "ˈbrøːɣəl", "Bruegel's": "ˈbrøːɣəls", "Rubens": "ˈrybəns", "Dante": "ˈdante"}
CHIRP = {}
