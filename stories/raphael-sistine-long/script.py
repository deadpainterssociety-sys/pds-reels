"""The script for the long video of 31 Dec 2026 (imported by plan.py): [text, pause_after_s, speed_mult] per phrase.
Throughline: Raphael's Sistine Madonna (Gemäldegalerie Alte Meister, Dresden, 1512-13), told as one question: what is the
child looking at? The idea (by ~60 s) deepens it: this mother isn't showing you her baby, she is carrying him towards
something that frightens them both. Guided looking (I), the coffin theory, a tempting wrong answer (II), the painting sold
away from the place that explained it, and the people who saw the fear and couldn't name it (III), Vasily Grossman in
Moscow in 1955, who recognised the look from Treblinka (IV), and the answer: a crucifix stood opposite, and Dresden put one
back in 2020 (V). It closes on the child's face: the cross is gone, and the viewer stands where it stood.
Told as a secret (LONG.md step 3): "you" and the present tense in front of the painting; hedges where the sources hedge
(the pope's features, the coffin, Augustus's throne-room line)."""
L = [
 # cold open (≤ 25 s)
 ("cold1", [["This child has just seen something terrible.", 0.9, 0.89]]),
 ("cold2", [["You know this painting.", 0.4, 0.93], ["You know the two bored angels at the bottom.", 0.7, 0.93]]),
 ("cold3", [["Now look up.", 0.5, 0.89], ["Look at his eyes.", 0.6, 0.89], ["Those are not a baby's eyes.", 0.8, 0.89]]),
 ("cold4", [["His mother has seen it too.", 0.6, 0.91], ["So what are they looking at?", 4.3, 0.87]]),
 # I. Look Up
 ("c1a", [["Start with the curtain.", 0.4, 0.93], ["Raphael painted it, with its rod and its little rings,", 0.2, 0.95],
          ["as if someone has just pulled it open.", 0.5, 0.93], ["And there they are.", 1.0, 0.89]]),
 ("c1b", [["Now look at what is behind her.", 0.4, 0.93], ["It looks like mist.", 0.6, 0.93], ["Come closer.", 0.6, 0.89],
          ["The mist is made of faces.", 0.5, 0.89], ["Dozens of them,", 0.2, 0.93], ["watching.", 1.0, 0.87]]),
 ("c1c", [["You've seen Raphael's other Madonnas.", 0.3, 0.95], ["The mother is gentle.", 0.25, 0.93], ["The child plays with a bird,", 0.2, 0.95],
          ["or almost smiles at you.", 0.9, 0.91]]),
 ("c1d", [["Not here.", 0.6, 0.87], ["His hair is a mess.", 0.3, 0.93], ["His mouth is shut tight.", 0.3, 0.93],
          ["He is pressing himself against her cheek,", 0.2, 0.93], ["the way a child does", 0.15, 0.93], ["when a stranger walks into the room.", 1.0, 0.89]]),
 ("c1e", [["Now look down, at her feet.", 0.4, 0.93], ["They are bare.", 0.3, 0.93], ["And one is in front of the other.", 0.7, 0.91],
          ["She is walking.", 0.8, 0.87]]),
 ("c1f", [["That is the uncomfortable thing about this picture.", 0.4, 0.93], ["She isn't showing you her baby.", 0.4, 0.91],
          ["She is carrying him", 0.15, 0.91], ["towards the thing that scares him.", 0.6, 0.89], ["And she doesn't stop.", 1.2, 0.85]]),
 ("c1g", [["Two saints are with her.", 0.3, 0.95], ["The old man on the left is Sixtus,", 0.2, 0.95], ["a pope who was killed for his faith.", 0.6, 0.93],
          ["Follow his hand.", 0.4, 0.91], ["It points straight out of the painting.", 0.6, 0.91],
          ["Whatever they are looking at,", 0.2, 0.93], ["he is pointing at it.", 0.6, 0.89], ["It is on your side.", 3.2, 0.87]]),
 # II. The Coffin
 ("c2a", [["For a while,", 0.2, 0.93], ["some people thought they had the answer.", 0.5, 0.93], ["It starts with the man who paid.", 0.9, 0.91]]),
 ("c2b", [["This is Pope Julius the Second.", 0.4, 0.93], ["Raphael painted him too:", 0.2, 0.95], ["tired, silent, looking at the floor.", 0.6, 0.91],
          ["In 1512, he almost certainly ordered our Madonna.", 0.4, 0.95], ["In February 1513,", 0.2, 0.95], ["he was dead.", 1.0, 0.87]]),
 ("c2c", [["Now look at the very bottom of the painting.", 0.4, 0.93], ["What are those two angels leaning on?", 0.8, 0.89]]),
 ("c2d", [["A German scholar asked exactly that.", 0.4, 0.95], ["It looks like a plank of wood.", 0.6, 0.91],
          ["His answer was a coffin.", 1.1, 0.87]]),
 ("c2e", [["In his theory,", 0.2, 0.95], ["Raphael made this picture for the days when a dead pope lay on display.", 0.4, 0.95],
          ["It rested on the coffin itself.", 0.6, 0.91], ["So the Virgin was stepping down out of heaven", 0.15, 0.93], ["towards a corpse.", 1.0, 0.87]]),
 ("c2f", [["It is a wonderful story.", 0.3, 0.93], ["One of the most famous essays of the twentieth century repeated it as a fact.", 0.7, 0.95],
          ["But the museum that owns the painting tells it differently,", 0.2, 0.95], ["and so does the oldest source we have.", 0.9, 0.91]]),
 ("c2g", [["Raphael painted it for the high altar of a monastery,", 0.2, 0.95], ["San Sisto,", 0.2, 0.93], ["in a town called Piacenza.", 0.6, 0.93],
          ["In that version there is no coffin.", 0.5, 0.91], ["But there was something else in that church.", 3.2, 0.87]]),
 # III. The Sale
 ("c3a", [["And then the painting was taken away from it.", 1.0, 0.89]]),
 ("c3b", [["For almost two hundred and fifty years,", 0.2, 0.95], ["hardly anyone outside that church noticed her.", 0.6, 0.93],
          ["Then the monks ran out of money.", 0.9, 0.91]]),
 ("c3c", [["The buyer was Augustus the Third,", 0.2, 0.95], ["king of Poland and ruler of Saxony.", 0.5, 0.95],
          ["The haggling took nearly two years.", 0.4, 0.95], ["She crossed Europe in winter,", 0.2, 0.93], ["standing upright in a box.", 0.9, 0.91]]),
 ("c3d", [["On the first of March, 1754,", 0.2, 0.95], ["they opened it in Dresden.", 0.5, 0.93],
          ["The story goes that the king pushed his own throne aside.", 0.4, 0.93], ["*Make room for the great Raphael!*", 1.0, 0.89]]),
 ("c3e", [["The box held the painting.", 0.4, 0.91], ["It didn't hold the reason he is afraid.", 1.1, 0.87]]),
 ("c3f", [["Dresden made her a star.", 0.5, 0.93], ["The two angels were copied on their own,", 0.2, 0.95],
          ["and ended up on everything.", 0.4, 0.93], ["She even sold soap.", 1.0, 0.89]]),
 ("c3g", [["But some people looked at the child.", 0.6, 0.91], ["The philosopher Schopenhauer wrote about his horrified stare.", 0.9, 0.91]]),
 ("c3h", [["And around 1900,", 0.2, 0.95], ["a teenage girl walked into the gallery alone,", 0.2, 0.95], ["and stood here for two hours.", 0.6, 0.91],
          ["Her doctor asked her what she had seen in it.", 0.4, 0.95], ["She couldn't explain.", 0.4, 0.93],
          ["In the end she just said:", 0.2, 0.93], ["*the Madonna.*", 0.9, 0.87], ["Her doctor was Sigmund Freud.", 3.2, 0.89]]),
 # IV. The Man Who Knew
 ("c4a", [["One man thought he knew that look.", 0.6, 0.91], ["He had seen where it leads.", 1.0, 0.87]]),
 ("c4b", [["In February 1945,", 0.2, 0.95], ["Dresden burned.", 0.6, 0.89], ["The Madonna was safe,", 0.2, 0.93], ["hidden in a tunnel outside the city.", 0.5, 0.93],
          ["Soviet soldiers found her,", 0.2, 0.95], ["and took her to Moscow.", 0.4, 0.93], ["She was kept from the public for ten years.", 0.9, 0.91]]),
 ("c4c", [["In 1955,", 0.2, 0.95], ["just before she was sent home,", 0.2, 0.95], ["Moscow was allowed to see her.", 0.6, 0.93],
          ["In the crowd was a writer,", 0.2, 0.95], ["Vasily Grossman.", 0.9, 0.89]]),
 ("c4d", [["Grossman was Jewish.", 0.4, 0.93], ["His mother had been murdered in 1941,", 0.2, 0.93], ["with the Jews of her town.", 0.6, 0.91],
          ["In 1944 he had walked into what was left of Treblinka,", 0.2, 0.95], ["the death camp.", 0.6, 0.89],
          ["He found a child's building block in the ruins,", 0.2, 0.93], ["and kept it on his desk", 0.15, 0.93], ["until he died.", 1.2, 0.85]]),
 ("c4e", [["He stood where you are now,", 0.2, 0.93], ["looked up,", 0.3, 0.91], ["and recognised them.", 1.0, 0.87]]),
 ("c4f", [["He wrote that he knew her", 0.15, 0.93], ["by the look in her eyes.", 0.5, 0.91], ["He knew her son", 0.15, 0.93],
          ["*by the strange, unchildlike look on his own face.*", 1.1, 0.87]]),
 ("c4g", [["This, he wrote,", 0.2, 0.93], ["was how mothers and children looked", 0.2, 0.91], ["when they saw the gas chambers.", 1.2, 0.85]]),
 ("c4h", [["He didn't believe in God.", 0.4, 0.93], ["And in 1955,", 0.2, 0.93], ["nobody had yet explained that stare.", 0.6, 0.93],
          ["He only knew what he was looking at:", 0.3, 0.91], ["a mother,", 0.3, 0.89], ["and a child who understands.", 3.2, 0.85]]),
 # V. What He Sees
 ("c5a", [["So let's put her back where she belongs.", 0.9, 0.91]]),
 ("c5b", [["San Sisto was a church for monks.", 0.4, 0.95], ["Between them and everyone else", 0.15, 0.95], ["stood a wall, a choir screen.", 0.6, 0.93],
          ["It is gone now.", 0.4, 0.91], ["But in 1991,", 0.2, 0.95], ["an art historian worked out", 0.15, 0.95], ["what had been standing on top of it.", 1.0, 0.87]]),
 ("c5c", [["A cross.", 1.2, 0.83]]),
 ("c5d", [["A crucifix,", 0.2, 0.91], ["high up, across from the altar,", 0.2, 0.93], ["with its back to the painting.", 0.6, 0.91],
          ["An old fresco in Assisi shows you what that looks like from behind.", 0.4, 0.95], ["Bare wood.", 0.9, 0.87]]),
 ("c5e", [["That is what the child is staring at.", 0.6, 0.89], ["He is looking at the way he is going to die.", 1.2, 0.85]]),
 ("c5f", [["In 2020,", 0.2, 0.95], ["the museum in Dresden put it back.", 0.4, 0.93], ["They built a screen opposite the painting,", 0.2, 0.95],
          ["with a crucifix on top.", 0.5, 0.93], ["And suddenly,", 0.2, 0.93], ["their fear made sense.", 1.0, 0.89]]),
 ("c5g", [["Now you can read it.", 0.4, 0.91], ["The old pope points at the cross.", 0.5, 0.91], ["The child sees it,", 0.2, 0.91], ["and shrinks back.", 0.5, 0.89],
          ["His mother sees it.", 0.6, 0.89], ["And she takes another step.", 1.2, 0.85]]),
 ("c5h", [["The exhibition ended.", 0.4, 0.93], ["The cross was taken down again.", 0.6, 0.91], ["If you go to Dresden today,", 0.2, 0.93],
          ["there is nothing in front of her.", 0.6, 0.91], ["Only you.", 1.2, 0.85]]),
 ("c5i", [["Look at his eyes one last time.", 0.6, 0.89], ["You are standing where the cross stood.", 0.8, 0.87],
          ["What frightens him now,", 0.3, 0.87], ["is us.", 0.3, 0.83]]),
 # no "It hangs in…" line in long videos (Gigi, 29 Nov 2026): the painting alone with the music, then the end screen
]
SAY = {"1512": "fifteen twelve", "1513": "fifteen thirteen", "1754": "seventeen fifty-four", "1900": "nineteen hundred", "1945": "nineteen forty-five",
       "1955": "nineteen fifty-five", "1941": "nineteen forty-one", "1944": "nineteen forty-four", "1991": "nineteen ninety-one", "2020": "twenty twenty"}
# Kokoro check only
IPA = {"Raphael": "ɹˈæfeɪəl", "Raphael's": "ɹˈæfeɪəlz", "Sixtus": "sˈɪkstəs", "San": "sˈæn", "Sisto": "sˈiːstoʊ", "Piacenza": "pjɑːtʃˈɛntsə", "Schopenhauer": "ʃˈoʊpənhˌaʊɚ",
       "Dresden": "dɹˈɛzdən", "Vasily": "vəsˈiːli", "Grossman": "ɡɹˈɔːsmən", "Treblinka": "tɹəblˈɪŋkə", "Assisi": "əsˈiːsi", "Sigmund": "sˈɪɡmənd", "Freud": "fɹˈɔɪd"}
# the final voice (Chirp): every non-English name in its own language
CHIRP_IPA = {"Sisto": "ˈsisto", "Piacenza": "pjaˈtʃɛntsa", "Schopenhauer": "ˈʃoːpn̩ˌhaʊɐ", "Dresden": "ˈdʁeːsdn̩", "Vasily": "vɐˈsʲilʲɪj", "Grossman": "ˈɡrosmən",
             "Treblinka": "trɛˈblinka", "Assisi": "asˈsizi", "Sigmund": "ˈziːkmʊnt", "Freud": "fʁɔʏt", "Raphael": "ˈræfeɪəl", "Raphael's": "ˈræfeɪəlz", "Sixtus": "ˈsɪkstəs", "San": "san"}
CHIRP = {}
