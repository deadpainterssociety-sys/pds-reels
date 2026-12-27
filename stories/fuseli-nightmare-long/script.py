"""The script for the long video of 4 Jan 2027 (imported by plan.py): [text, pause_after_s, speed_mult] per phrase.
Throughline: Henry Fuseli's The Nightmare (Detroit Institute of Arts, 1781), told as one question: who is the woman under
the demon? The idea (by ~60-90 s) deepens it: it is her bed, but it may not be her dream. Guided looking (I), the painter
and the letter about Anna Landolt that he sent to her uncle (II), the picture London couldn't stop looking at, where nobody
gives her a name (III), Mary Wollstonecraft's daughter, who put the same bed in Frankenstein and blamed the man who made
the monster, and Freud's wall (IV), and the answer, as far as there is one: the portrait hidden on the back of the canvas (V).
It closes on the cold open: the demon looks at you, and on the other side so does she.
Told as a secret (LONG.md step 3): hedges where the sources hedge (who she is, who the demon is, the raw meat)."""
L = [
 # cold open (≤ 25 s)
 ("cold1", [["Something is sitting on this woman.", 0.9, 0.89]]),
 ("cold2", [["She can't push it off.", 0.4, 0.92], ["She can't scream.", 0.6, 0.91], ["And it isn't looking at her.", 0.6, 0.91], ["It is looking at you.", 0.9, 0.87]]),
 ("cold3", [["Everybody asks what that thing is.", 0.4, 0.94], ["There is a better question.", 0.7, 0.92]]),
 ("cold4", [["Who is she?", 0.9, 0.86], ["The answer may be on the back of the painting.", 4.3, 0.89]]),
 # I. On Her Chest
 ("c1a", [["Start with her hand.", 0.4, 0.93], ["It has dropped so far that it touches the floor.", 0.5, 0.93],
          ["Now her head.", 0.3, 0.92], ["It hangs off the end of the bed,", 0.2, 0.94], ["with her throat wide open.", 1.0, 0.89]]),
 ("c1b", [["Look at the little table.", 0.4, 0.93], ["A bottle,", 0.2, 0.93], ["a pink jar,", 0.2, 0.93], ["the things you leave by a bed.", 0.6, 0.93],
          ["This isn't hell.", 0.4, 0.91], ["This is a bedroom.", 1.0, 0.87]]),
 ("c1c", [["Now look into the dark.", 0.5, 0.91], ["A horse has pushed its head through the curtain.", 0.5, 0.93], ["Its eyes are white.", 0.9, 0.88]]),
 ("c1d", [["You'd think that's the joke:", 0.2, 0.94], ["the night,", 0.2, 0.92], ["and the mare.", 0.6, 0.92], ["But the word is much older than that.", 0.4, 0.94],
          ["A mare was a spirit.", 0.3, 0.92], ["It came at night,", 0.2, 0.93], ["and it sat on you,", 0.2, 0.91], ["until you couldn't breathe.", 1.0, 0.87]]),
 ("c1e", [["So the horse isn't the nightmare.", 0.4, 0.92], ["That is.", 1.0, 0.85]]),
 ("c1f", [["You may even have met it.", 0.4, 0.92], ["You wake up,", 0.2, 0.93], ["you can't move,", 0.2, 0.92], ["and something is in the room.", 0.6, 0.9],
          ["Doctors call it sleep paralysis.", 0.4, 0.95], ["And some of them see it in this picture.", 0.9, 0.93]]),
 ("c1g", [["But look at her face.", 0.5, 0.91], ["Her cheeks are red.", 0.4, 0.92], ["Scholars see terror in this body.", 0.4, 0.94],
          ["They see pleasure, too.", 0.6, 0.91], ["And that brings us to the uncomfortable thing.", 0.7, 0.92]]),
 ("c1h", [["It's her bed.", 0.5, 0.89], ["But it may not be her dream.", 3.2, 0.86]]),
 # II. The Letter
 ("c2a", [["The man who painted this used to be a preacher.", 0.9, 0.91]]),
 ("c2b", [["Henry Fuseli was a minister of the church in Zurich,", 0.2, 0.95], ["until he exposed a corrupt official", 0.2, 0.95],
          ["and had to leave the country.", 0.6, 0.93], ["In London, he became a painter.", 0.6, 0.94],
          ["People said he ate raw meat at night,", 0.2, 0.94], ["to give himself *splendid dreams.*", 1.0, 0.89]]),
 ("c2c", [["In 1779, back in Zurich,", 0.2, 0.95], ["he met Anna Landolt.", 0.5, 0.91], ["She was about twenty.", 0.3, 0.93], ["He was nearly forty.", 0.6, 0.92],
          ["She was clever, funny, and rich.", 0.4, 0.94], ["He wanted to marry her.", 0.7, 0.92]]),
 ("c2d", [["Her father said no.", 1.0, 0.86]]),
 ("c2e", [["Fuseli went back to London", 0.2, 0.94], ["almost out of his mind.", 0.5, 0.91], ["And in June, he wrote a letter.", 0.9, 0.9]]),
 ("c2f", [["*Last night I had her in bed with me,*", 0.4, 0.88], ["it says.", 0.7, 0.92], ["*Anyone who touches her now", 0.15, 0.89], ["commits adultery and incest.*", 0.6, 0.88],
          ["*She is mine.*", 0.4, 0.86], ["*And have her I will.*", 1.1, 0.85]]),
 ("c2g", [["He says he'll do it,", 0.2, 0.93], ["or die trying.", 0.4, 0.92], ["And perhaps,", 0.2, 0.91], ["kill somebody too.", 1.0, 0.86]]),
 ("c2h", [["It was a dream.", 0.4, 0.91], ["None of it had happened.", 0.6, 0.91], ["And the man he sent it to,", 0.2, 0.94], ["his best friend, Lavater,", 0.3, 0.93],
          ["was Anna's uncle.", 1.1, 0.87]]),
 ("c2i", [["Anna married somebody else.", 0.6, 0.91], ["And two years after that letter,", 0.2, 0.94], ["Fuseli painted a woman on a bed,", 0.2, 0.92],
          ["with a creature on top of her", 0.2, 0.91], ["that won't get off.", 3.2, 0.86]]),
 # III. Twenty Guineas
 ("c3a", [["London saw her in the spring of 1782.", 0.7, 0.93]]),
 ("c3b", [["In those days a serious painting had to have a story.", 0.3, 0.95], ["The Bible,", 0.2, 0.93], ["a myth,", 0.2, 0.93], ["a play.", 0.5, 0.93],
          ["This one had nothing to hide behind.", 0.5, 0.92], ["Just a woman,", 0.2, 0.91], ["and that.", 1.0, 0.86]]),
 ("c3c", [["One newspaper admitted it was the work of a genius,", 0.2, 0.95], ["and *unfit for furniture.*", 0.7, 0.9],
          ["Horace Walpole had written the first Gothic novel in English.", 0.3, 0.95], ["Even he wrote just one word.", 0.5, 0.92], ["*Shocking.*", 1.1, 0.84]]),
 ("c3d", [["Fuseli sold it for twenty guineas.", 0.5, 0.93], ["The man who printed copies of it", 0.15, 0.95], ["made more than five hundred pounds.", 0.7, 0.93],
          ["Soon the demon was everywhere.", 0.9, 0.91]]),
 ("c3e", [["Cartoonists put it on politicians.", 0.5, 0.94], ["Fuseli painted it again, too,", 0.2, 0.94], ["and this time,", 0.2, 0.92], ["he made it grin.", 1.0, 0.87]]),
 ("c3f", [["Everyone knew the title.", 0.4, 0.93], ["The Nightmare.", 0.6, 0.89], ["The demon got a name.", 0.4, 0.91], ["The woman never did.", 3.2, 0.86]]),
 # IV. The Wedding Night
 ("c4a", [["Ten years later,", 0.2, 0.93], ["a woman wanted Fuseli.", 0.8, 0.9]]),
 ("c4b", [["Mary Wollstonecraft had just written a famous defence of women's rights.", 0.5, 0.95],
          ["She fell so hard for him", 0.15, 0.93], ["that she went to his wife,", 0.2, 0.93], ["and asked to live with them both.", 0.7, 0.91], ["His wife told her never to come back.", 0.9, 0.89]]),
 ("c4c", [["Five years after that, she died,", 0.2, 0.93], ["days after giving birth to a girl.", 0.6, 0.91], ["They called the girl Mary, too.", 0.5, 0.92],
          ["Fuseli used to visit the house where she grew up.", 0.5, 0.94], ["And at eighteen,", 0.2, 0.93], ["she began to write *Frankenstein.*", 1.0, 0.88]]),
 ("c4d", [["Do you remember the wedding night?", 0.5, 0.92], ["Victor Frankenstein hears a scream.", 0.3, 0.93], ["He runs into the bedroom,", 0.2, 0.93], ["and there is his bride,", 0.4, 0.91],
          ["*thrown across the bed,*", 0.3, 0.88], ["*her head hanging down.*", 1.1, 0.86]]),
 ("c4e", [["You know that bed.", 0.8, 0.89], ["But Mary Shelley changed one thing.", 0.5, 0.92], ["In her book,", 0.2, 0.93], ["the monster didn't come out of the dark.", 0.4, 0.92],
          ["A man made it.", 1.2, 0.85]]),
 ("c4f", [["A century later,", 0.2, 0.94], ["a visitor walked into an apartment in Vienna,", 0.2, 0.95], ["and saw this demon on the wall.", 0.6, 0.92],
          ["The apartment belonged to Sigmund Freud.", 0.7, 0.91], ["Freud wrote about everybody's dreams.", 0.4, 0.94], ["He never wrote a word about this one.", 3.2, 0.88]]),
 # V. The Other Side
 ("c5a", [["In the 1940s,", 0.2, 0.95], ["the director of the museum in Detroit wanted to buy it.", 0.4, 0.95], ["His board thought it was too strange.", 0.6, 0.93],
          ["So he borrowed it,", 0.2, 0.93], ["and hung it in his own office.", 0.8, 0.91]]),
 ("c5b", [["When it was finally theirs,", 0.2, 0.94], ["the restorers noticed something.", 0.4, 0.93], ["An extra piece of canvas,", 0.2, 0.93], ["covering the back.", 0.6, 0.91],
          ["They took it off.", 1.3, 0.87]]),
 ("c5c", [["And there she was.", 1.8, 0.83]]),
 ("c5d", [["Awake.", 0.7, 0.86], ["On her feet.", 0.7, 0.87], ["The same red curtain behind her.", 0.6, 0.91], ["One hand isn't even finished.", 0.6, 0.91],
          ["And she is looking straight at you.", 1.2, 0.87]]),
 ("c5e", [["There is no name on her.", 0.4, 0.92], ["The museum just calls her a lady.", 0.6, 0.93], ["But the scholar who studied the discovery", 0.15, 0.95],
          ["thought he knew.", 0.4, 0.92], ["He said it was Anna.", 0.8, 0.88], ["Many others agree.", 0.4, 0.92], ["Nobody can prove it.", 1.0, 0.89]]),
 ("c5f", [["But if they're right,", 0.3, 0.91], ["turn the painting around,", 0.3, 0.91], ["and read it again.", 0.8, 0.88]]),
 ("c5g", [["*Last night I had her in bed with me.*", 1.0, 0.86], ["Then the woman is Anna.", 0.5, 0.9], ["And the thing on her chest,", 0.2, 0.91], ["these scholars say,", 0.3, 0.92],
          ["is Fuseli.", 1.2, 0.84]]),
 ("c5g2", [["This is how he drew himself.", 0.6, 0.91], ["Staring at you,", 0.3, 0.91], ["with his chin in his hands.", 1.2, 0.87]]),
 ("c5h", [["So it was never her nightmare.", 0.6, 0.89], ["It was his dream.", 0.7, 0.86], ["He just painted what it looked like", 0.15, 0.91], ["from the other side.", 1.3, 0.85]]),
 ("c5i", [["Today the demon hangs where everyone can see him.", 0.5, 0.92], ["The portrait is still there, on the back,", 0.2, 0.92], ["with her face to the wall.", 1.1, 0.87]]),
 ("c5j", [["So look at it one last time.", 0.6, 0.9], ["He is still looking at you.", 0.9, 0.87], ["And on the other side,", 0.4, 0.87], ["so is she.", 0.3, 0.82]]),
 # no "It hangs in…" line in long videos (Gigi, 29 Nov 2026): the painting alone with the music, then the end screen
]
SAY = {"1779": "seventeen seventy-nine", "1782": "seventeen eighty-two", "1940s": "nineteen forties"}
# Kokoro check only
IPA = {"Fuseli": "fjˈuːzəli", "Zurich": "zˈʊɹɪk", "Landolt": "lˈændɔlt", "Lavater": "lˈɑːvɑːtɚ", "Wollstonecraft": "wˈʊlstənkɹˌæft", "Walpole": "wˈɔːlpoʊl",
       "Sigmund": "sˈɪɡmənd", "Freud": "fɹˈɔɪd", "Anna": "ˈɑːnə", "Anna's": "ˈɑːnəz"}
CHIRP_IPA = {"Walpole": "ˈwɔːlpoʊl", "Landolt": "ˈlandɔlt", "Lavater": "ˈlaːvaːtɐ", "Sigmund": "ˈziːkmʊnt", "Freud": "fʁɔʏt", "Fuseli": "ˈfjuːzəli", "Anna": "ˈana", "Anna's": "ˈanas", "Zurich": "ˈzjʊərɪk", "Wollstonecraft": "ˈwʊlstənkrɑːft"}
CHIRP = {}
