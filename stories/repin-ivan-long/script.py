"""The script for the long video of 19 Dec 2026 (E4 arm B, a 4–6-minute film; imported by plan.py): [text, pause_after_s, speed_mult].
Throughline: Ilya Repin's Ivan the Terrible and His Son Ivan, 16 November 1581 (1883–85, State Tretyakov Gallery, Moscow).
The idea (by ~60 s): the most powerful man in the country has just destroyed the one thing his power was meant to protect,
his own future, and the painting shows him understanding it; that is what rulers and believers have tried to make it
stop saying for 140 years. Guided looking is the spine (his eyes, his hands, the blood, the dropped staff, the son's face).
The painter comes second: 1881, a tsar killed by a bomb, a piece of music called Revenge, the 'bloody streak'. The human
crack: Repin frightened of his own canvas, hiding it; Garshin, the writer who sat for the son. The turn two thirds in: the
new tsar, whose own father had been murdered, bans it. Then the knife (1913, in the Romanovs' 300th year), the letter
(2013), the pole (2018); the answer and the circle back to his eyes. Told as a secret, not a documentary (LONG.md step 3).
Our own order and sources, not another channel's script."""
L = [
 # cold open (≤ 25 s)
 ("cold1", [["This man has just killed his own son.", 1.0, 0.86]]),
 ("cold2", [["He is the tsar of Russia.", 0.6, 0.9], ["And this painting of him", 0.15, 0.92], ["has been banned,", 0.25, 0.9],
            ["slashed with a knife,", 0.25, 0.9], ["and attacked with a metal pole.", 0.9, 0.9]]),
 ("cold3", [["What does it show", 0.15, 0.9], ["that people cannot *stand* to see?", 4.3, 0.88]]),   # the title's own moment
 # I. Look at His Eyes: the guided looking, then the idea
 ("c1a", [["Look at his eyes first.", 0.5, 0.9], ["Bloodshot.", 0.6, 0.86],
          ["They are not the eyes of a monster.", 0.3, 0.9], ["They are the eyes of a man", 0.15, 0.92], ["who has just understood.", 1.0, 0.86]]),
 ("c1b", [["Now look at his hands.", 0.5, 0.9], ["One arm holds his son against him.", 0.3, 0.92],
          ["The other hand presses on the wound,", 0.15, 0.92], ["trying to hold the blood in.", 1.0, 0.88]]),
 ("c1c", [["It doesn't work.", 0.4, 0.88], ["The blood runs through his fingers,", 0.2, 0.92], ["down his son's face.", 1.0, 0.88]]),
 ("c1d", [["Now look down.", 0.5, 0.88], ["On the carpet,", 0.2, 0.92], ["a dark pool.", 0.6, 0.88],
          ["And there, on the floor,", 0.2, 0.92], ["the weapon.", 0.4, 0.86], ["A heavy wooden staff.", 1.0, 0.88]]),
 ("c1e", [["In his early sketches,", 0.2, 0.92], ["the painter put the staff in the tsar's hand.", 0.4, 0.92],
          ["In the finished painting,", 0.2, 0.92], ["he has let it go.", 1.0, 0.86]]),
 ("c1f", [["Now look at the son.", 0.5, 0.9], ["His face is pale,", 0.2, 0.92], ["almost gentle.", 0.4, 0.9],
          ["One hand still holds him up off the floor.", 0.4, 0.9], ["He is not fighting him.", 1.0, 0.86]]),
 ("c1i", [["Here is what this painting says.", 0.5, 0.9], ["The most powerful man in the country", 0.15, 0.92],
          ["has just destroyed the one thing", 0.15, 0.92], ["his power was meant to protect.", 0.6, 0.9],
          ["His own future.", 3.0, 0.84]]),
 # II. A Bloody Year: the painter, briefly; the history as a reveal; the human crack
 ("c2a", [["The man who painted it was Ilya Repin.", 0.3, 0.92], ["And the idea did not come from a history book.", 1.0, 0.9]]),
 ("c2b", [["In March 1881,", 0.2, 0.92], ["revolutionaries killed the tsar of Russia", 0.15, 0.92], ["with a bomb,", 0.2, 0.9],
          ["in Saint Petersburg.", 1.0, 0.9]]),
 ("c2c", [["That year,", 0.2, 0.92], ["Repin heard a new piece of music", 0.15, 0.92], ["called *Revenge.*", 0.5, 0.88],
          ["He later wrote that a bloody streak", 0.15, 0.92],
          ["ran through that whole year.", 0.6, 0.9], ["He thought of Tsar Ivan.", 1.0, 0.88]]),
 ("c2d", [["The story was three hundred years old.", 0.4, 0.92], ["In November 1581,", 0.2, 0.92],
          ["Ivan the Terrible,", 0.2, 0.9], ["in a rage,", 0.2, 0.9], ["struck his son and heir on the head with his staff.", 0.5, 0.92],
          ["The young man was twenty-seven.", 0.4, 0.9], ["He did not survive.", 1.0, 0.86]]),
 ("c2e", [["Why?", 0.4, 0.88], ["One account says it began with the son's pregnant wife,", 0.15, 0.93],
          ["seen by the tsar in her undergown.", 0.4, 0.92], ["Others speak of politics.", 0.4, 0.92],
          ["Historians still cannot be sure.", 1.0, 0.9]]),
 ("c2f", [["But they know what came after.", 0.4, 0.92], ["The younger brother who took the throne", 0.15, 0.92],
          ["was the last tsar of his dynasty.", 0.4, 0.92], ["When he died,", 0.2, 0.92], ["Russia fell into years of chaos.", 1.0, 0.88]]),
 ("c2g", [["Repin later admitted,", 0.3, 0.92],
          ["at times I became frightened.", 0.4, 0.88], ["I turned away from this painting.", 0.4, 0.88], ["I hid it.", 1.0, 0.84]]),
 ("c2h", [["But something kept pushing him back to it.", 1.0, 0.9]]),
 ("c2i", [["For the tsar,", 0.2, 0.92], ["an older painter friend sat for him.", 0.4, 0.92], ["For the son,", 0.2, 0.92],
          ["a young writer,", 0.2, 0.92], ["Vsevolod Garshin,", 0.3, 0.88], ["who suffered from mental illness.", 0.6, 0.92], ["Three years after the painting was finished,", 0.2, 0.92],
          ["Garshin took his own life.", 3.0, 0.86]]),
 # III. Banned by a Tsar: the turn
 ("c3a", [["Early in 1885,", 0.2, 0.92], ["the painting went on show in Saint Petersburg.", 1.0, 0.92]]),
 ("c3b", [["Then it reached the new tsar,", 0.2, 0.92], ["Alexander the Third.", 0.6, 0.88],
          ["Remember,", 0.2, 0.9], ["his own father was the tsar", 0.15, 0.92], ["killed by that bomb,", 0.2, 0.9],
          ["four years earlier.", 1.0, 0.88]]),
 ("c3d", [["On the first of April 1885,", 0.2, 0.92], ["the tsar banned it.", 0.6, 0.86],
          ["It was not to be shown,", 0.2, 0.92], ["or reproduced.", 0.5, 0.9],
          ["It is said to be the first painting ever banned in Russia.", 1.0, 0.9]]),
 ("c3e", [["A tsar,", 0.2, 0.9], ["shown as a man who kills his own heir.", 0.6, 0.88],
          ["Even one dead for three hundred years", 0.15, 0.92], ["was too close.", 1.0, 0.86]]),
 ("c3f", [["The ban was lifted three months later.", 0.4, 0.92], ["But the painting had already found its enemies.", 3.0, 0.88]]),
 # IV. Enough Blood: the knife, the letter, the pole; the answer and the circle back
 ("c4a", [["Look at their faces again.", 0.6, 0.9], ["In January 1913,", 0.2, 0.92],
          ["a young icon painter", 0.15, 0.92], ["walked up to this canvas with a knife.", 0.5, 0.92], ["Three cuts,", 0.3, 0.88],
          ["straight through the faces.", 0.6, 0.86], ["He shouted,", 0.2, 0.9], ["enough deaths,", 0.3, 0.88], ["enough blood!", 1.0, 0.84]]),
 ("c4c", [["The gallery's keeper,", 0.2, 0.92], ["the story goes,", 0.2, 0.92],
          ["threw himself under a train.", 0.6, 0.88], ["And Repin,", 0.2, 0.92], ["now sixty-eight,", 0.2, 0.92],
          ["came to Moscow to paint the faces again.", 1.0, 0.9]]),
 ("c4d", [["A hundred years later,", 0.2, 0.92], ["it was still too much.", 0.5, 0.88],
          ["In 2013,", 0.2, 0.92], ["Orthodox activists asked for it to be taken down.", 0.4, 0.92],
          ["They called it vile,", 0.2, 0.9], ["slanderous and false.", 0.4, 0.88], ["There was no proof,", 0.15, 0.92],
          ["they said,", 0.2, 0.92], ["that Ivan killed his son.", 0.5, 0.9], ["The gallery refused.", 1.0, 0.86]]),
 ("c4e", [["In 2018,", 0.2, 0.92], ["a man grabbed a metal pole", 0.15, 0.92],
          ["and smashed the glass.", 0.3, 0.9], ["The canvas tore in three places.", 0.5, 0.9],
          ["In court,", 0.2, 0.92], ["he called Ivan the Terrible a saint.", 1.0, 0.86]]),
 ("c4f", [["So what does this painting show", 0.15, 0.9], ["that people cannot stand to see?", 0.8, 0.88],
          ["Not a monster.", 0.5, 0.86], ["A father.", 0.6, 0.84], ["A ruler who has just killed his own future,", 0.2, 0.88],
          ["and knows it.", 1.2, 0.82]]),
 ("c4g", [["Look at his eyes one last time.", 0.6, 0.88], ["For a hundred and forty years,", 0.2, 0.9],
          ["people have fought this painting", 0.15, 0.9], ["over what he did.", 0.8, 0.88],
          ["The painting never argues.", 0.5, 0.86], ["It just shows you his face.", 0.3, 0.82]]),
 # no "It hangs in…" line in long videos (Gigi, 29 Nov 2026): the painting alone with the music, then the end screen
]
SAY = {"1881": "eighteen eighty-one", "1581": "fifteen eighty-one", "1885": "eighteen eighty-five", "1913": "nineteen thirteen",
       "2013": "twenty thirteen", "2018": "twenty eighteen"}
IPA = {"Repin": "ɹˈɛpɪn", "Ilya": "ɪljˈɑː", "Garshin": "ɡˈɑːɹʃɪn", "Vsevolod": "fsˈɛvəlɑd"}
CHIRP_IPA = {"Repin": "ˈrʲepʲɪn", "Ilya": "ɪˈlʲja", "Garshin": "ˈɡarʂɨn", "Vsevolod": "ˈfsʲevəɫət"}
CHIRP = {}
