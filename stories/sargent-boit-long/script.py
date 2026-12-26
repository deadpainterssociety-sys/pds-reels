"""The script for the long video of 2 Jan 2027 (E4 arm B, a 4–6-minute film; imported by plan.py): [text, pause_after_s, speed_mult].
Throughline: Sargent's The Daughters of Edward Darley Boit (1882, Museum of Fine Arts, Boston).
The one big question (cold open, answered only in chapter IV): who is missing from this room?
The idea (by ~60 s): growing up, in this room, looks like fading into the dark. The turn two thirds in: the two girls in the
dark are the two who broke down. The answer: Neddie, the firstborn, left in an institution in Massachusetts.
Hedges kept: 'some viewers believe', 'a historian has suggested', 'nobody can prove it', the two younger sisters were well.
Close the circle on Julia's eyes. Told as a secret, not a documentary."""
L = [
 # cold open (≤ 25 s)
 ("cold1", [["These four sisters are *disappearing.*", 1.0, 0.86]]),
 ("cold2", [["The youngest sits in the light.", 0.4, 0.9], ["The two eldest stand in the dark.", 0.4, 0.9],
            ["And one of them has turned her face away.", 0.9, 0.88]]),
 ("cold3", [["In the museum,", 0.15, 0.92], ["people have wept in front of them.", 0.9, 0.88]]),
 ("cold4", [["And someone is missing from this room.", 0.6, 0.88], ["*Who?*", 4.3, 0.84]]),   # the title's own moment
 # I. Four Girls: the guided looking, then the idea
 ("c1a", [["Start with the smallest.", 0.5, 0.9], ["Julia is four.", 0.4, 0.9], ["The light falls full on her,", 0.2, 0.92],
          ["and she is looking straight at you.", 1.0, 0.88]]),
 ("c1b", [["Look at the doll in her lap.", 0.4, 0.9], ["She named it after a French politician,", 0.2, 0.92], ["a man famous for fighting duels.", 0.5, 0.9],
          ["As an old lady,", 0.2, 0.92], ["she still remembered.", 1.0, 0.86]]),
 ("c1c", [["Now look left.", 0.5, 0.9], ["Mary Louisa is eight.", 0.4, 0.9], ["Red dress,", 0.2, 0.9], ["white apron,", 0.2, 0.9],
          ["hands behind her back.", 0.4, 0.88], ["Nobody stands with her.", 1.0, 0.86]]),
 ("c1d", [["Now step into the doorway.", 0.5, 0.9], ["Jane is twelve.", 0.4, 0.9], ["The light finds her face,", 0.2, 0.92],
          ["and the dark takes the rest.", 1.0, 0.86]]),
 ("c1e", [["And beside her,", 0.2, 0.9], ["Florence.", 0.4, 0.86], ["Fourteen,", 0.2, 0.9], ["the eldest.", 0.4, 0.88],
          ["She leans on a vase taller than she is,", 0.2, 0.92], ["and she looks into the dark.", 0.4, 0.88], ["You can barely find her face.", 1.0, 0.86]]),
 ("c1f", [["Four,", 0.3, 0.88], ["eight,", 0.3, 0.88], ["twelve,", 0.3, 0.88], ["fourteen.", 0.8, 0.86],
          ["Here is what this room seems to say.", 0.5, 0.9], ["You don't grow up.", 0.4, 0.86], ["You fade.", 1.2, 0.82]]),
 ("c1g", [["No game.", 0.4, 0.88], ["No smile.", 0.4, 0.88], ["No mother,", 0.3, 0.88], ["no father.", 3.0, 0.84]]),
 # II. A Black Hole: the painter, briefly; the empty mirror; the critic; the human crack (the vases)
 ("c2a", [["John Singer Sargent was twenty-six.", 0.4, 0.9], ["He painted this in Paris,", 0.2, 0.92], ["in 1882,", 0.2, 0.92],
          ["in the home of rich Americans", 0.15, 0.92], ["called Boit.", 1.0, 0.88]]),
 ("c2b", [["Three years earlier, in Madrid,", 0.2, 0.92], ["he had copied another little girl", 0.15, 0.92], ["in another big dark room.", 0.5, 0.9],
          ["*Las Meninas.*", 0.6, 0.86], ["There, a mirror on the back wall", 0.15, 0.92], ["shows you her parents.", 1.0, 0.88]]),
 ("c2c", [["Now look at the back of *this* room.", 0.6, 0.9], ["Sargent painted a mirror too.", 0.5, 0.9], ["There is a window in it.", 0.5, 0.88],
          ["And no one.", 1.2, 0.82]]),
 ("c2d", [["When Paris saw the painting,", 0.2, 0.92], ["one critic could not bear it.", 0.5, 0.9], ["*Cold and cruel,*", 0.3, 0.88], ["he wrote.", 0.4, 0.9],
          ["*They disturb me.*", 0.8, 0.84], ["He saw an abrupt black hole", 0.15, 0.9], ["where the wall ends.", 1.0, 0.86]]),
 ("c2e", [["He even wanted to cut the girls out,", 0.2, 0.92], ["one by one.", 0.5, 0.88], ["The big vase,", 0.2, 0.9], ["he said,", 0.15, 0.9],
          ["would sell for a lot.", 1.0, 0.88]]),
 ("c2f", [["This is that vase.", 0.5, 0.88], ["Six feet tall.", 0.4, 0.9], ["It crossed the Atlantic with the family", 0.15, 0.92], ["more than a dozen times.", 0.5, 0.9],
          ["When the pair reached the museum in 1986,", 0.2, 0.92], ["there were things inside.", 0.6, 0.88],
          ["A pink ribbon.", 0.4, 0.88], ["A tennis ball.", 0.4, 0.88], ["A paper airplane.", 1.0, 0.86]]),
 ("c2g", [["So somebody in that house did play.", 0.5, 0.9], ["Just not in this painting.", 3.0, 0.84]]),
 # III. Two in the Dark: the turn
 ("c3a", [["Some viewers believe Sargent saw something coming.", 0.5, 0.9], ["Because of what happened", 0.15, 0.9], ["to the two girls in the dark.", 1.0, 0.86]]),
 ("c3b", [["Jane broke down at eighteen.", 0.5, 0.88], ["They called it hysteria.", 0.4, 0.9], ["She was sent from one cure to the next,", 0.2, 0.92],
          ["and she never seems to have fully recovered.", 1.0, 0.88]]),
 ("c3c", [["She played the piano, stubbornly.", 0.4, 0.9], ["Her family mostly took it", 0.15, 0.92], ["for one more symptom.", 1.0, 0.86]]),
 ("c3d", [["Florence made a life of her own.", 0.4, 0.9], ["She played golf.", 0.3, 0.9], ["She helped build a golf course.", 0.4, 0.9],
          ["She made her home with another woman.", 1.0, 0.88]]),
 ("c3e", [["Then,", 0.2, 0.9], ["during the First World War,", 0.2, 0.92], ["the melancholy came.", 0.5, 0.88], ["*Crazy,*", 0.3, 0.86], ["her uncle wrote.", 0.5, 0.88],
          ["She was sent to an institution.", 0.6, 0.88], ["Two years later,", 0.2, 0.9], ["she was dead.", 1.2, 0.84]]),
 ("c3f", [["Be careful here.", 0.4, 0.9], ["The two younger sisters,", 0.2, 0.92], ["as far as anyone knows,", 0.2, 0.92], ["were well.", 0.4, 0.88],
          ["And no painter can see the future.", 0.9, 0.88], ["But the first child this family lost to an institution", 0.2, 0.9], ["was not Florence.", 3.0, 0.84]]),
 # IV. The Missing Child: the answer and the circle back
 ("c4a", [["So who is missing?", 0.6, 0.88], ["We call this painting the *Daughters* of Edward Darley Boit.", 0.4, 0.92],
          ["But that title came thirty years later.", 0.5, 0.9], ["Sargent showed it under another name.", 0.6, 0.9], ["*Portraits of Children.*", 1.0, 0.84]]),
 ("c4b", [["And there were other children.", 0.5, 0.88], ["Two boys.", 0.6, 0.86], ["One had died small,", 0.2, 0.9], ["and was buried in Rome.", 0.6, 0.88],
          ["The other was alive.", 1.2, 0.82]]),
 ("c4c", [["He was the firstborn.", 0.4, 0.9], ["They called him Neddie.", 0.6, 0.86], ["The doctors had a word for him too.", 0.5, 0.9], ["*Idiocy.*", 1.0, 0.82]]),
 ("c4d", [["He was about five", 0.15, 0.9], ["when he was put in an institution in Massachusetts,", 0.2, 0.92], ["for what they called feeble-minded youth.", 0.6, 0.9],
          ["His family moved to Europe.", 0.4, 0.9], ["Neddie stayed.", 1.0, 0.84]]),
 ("c4e", [["When his sisters posed in this hall,", 0.2, 0.92], ["he was still there,", 0.2, 0.9], ["an ocean away.", 0.5, 0.88], ["He died there,", 0.2, 0.9], ["in 1888.", 1.2, 0.84]]),
 ("c4f", [["Now look at the dark again.", 0.6, 0.88], ["All that empty space in the middle.", 0.5, 0.9], ["One historian has suggested", 0.15, 0.92],
          ["that Sargent may have kept it", 0.15, 0.9], ["for *him.*", 1.0, 0.82], ["Nobody can prove it.", 1.0, 0.86]]),
 ("c4g", [["But four sisters are fading in this room.", 0.4, 0.9], ["And their brother is already gone.", 1.2, 0.82]]),
 ("c4h", [["Look at Julia one last time.", 0.6, 0.88], ["She is looking at the place", 0.15, 0.9], ["where a mother and father would stand.", 0.7, 0.88],
          ["There is only *you.*", 0.3, 0.8]]),
 # no "It hangs in…" line in long videos (Gigi, 29 Nov 2026): the painting alone with the music, then the end screen
]
SAY = {"1882": "eighteen eighty-two", "1986": "nineteen eighty-six", "1888": "eighteen eighty-eight"}
IPA = {"Boit": "bˈɔɪt", "Meninas": "mənˈiːnəs", "Las": "lˈɑːs"}
CHIRP_IPA = {"Boit": "ˈbɔɪt", "Meninas": "meˈninas", "Las": "las"}
CHIRP = {}
