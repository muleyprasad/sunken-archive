#!/usr/bin/env python3
"""
The Sunken Archive — a command line "choose your own adventure" game.

Built for MLH Global Hack Week: Open Source Week
Challenge: "Use GitHub Copilot to Build a Simple Application"

Run it with:  python3 adventure.py

No dependencies. Works on Python 3.8+.
"""

import sys
import textwrap

WIDTH = 72


def wrap(text):
    return "\n".join(textwrap.fill(p, WIDTH) for p in text.split("\n"))


def choose(prompt, options):
    """Print numbered options and return the chosen key."""
    while True:
        print()
        print(wrap(prompt))
        for i, (key, label) in enumerate(options, start=1):
            print(f"  {i}. {label}")
        raw = input("> ").strip().lower()
        for i, (key, label) in enumerate(options, start=1):
            if raw in (str(i), key):
                return key
        print("Please pick one of the numbered options.")


class Game:
    def __init__(self):
        self.inventory = set()
        self.courage = 0          # tracked quietly; unlocks a braver ending
        self.pages = 0            # lore pages collected
        self.name = "traveler"

    def has(self, item):
        return item in self.inventory

    def take(self, item):
        self.inventory.add(item)

    # ------------------------------------------------------------------
    # Scenes. Each returns the name of the next scene, or an ending id.
    # ------------------------------------------------------------------

    def intro(self):
        print("=" * WIDTH)
        print("THE SUNKEN ARCHIVE".center(WIDTH))
        print("a choose your own adventure".center(WIDTH))
        print("=" * WIDTH)
        print()
        self.name = input("What is your name, traveler? ").strip() or "traveler"
        print()
        print(wrap(
            f"Welcome, {self.name}. Legend says that beneath the flooded city of "
            "Vess lies the Sunken Archive, a library that sank in a single night "
            "and took a thousand years of knowledge with it. At its heart sits "
            "the Tide Codex, a book that can supposedly command the waters "
            "themselves."
        ))
        print()
        print(wrap(
            "You stand at the old harbor gate at low tide. The water has pulled "
            "back farther than anyone alive has seen. For a few hours, the way "
            "down is open."
        ))
        return "harbor"

    def harbor(self):
        choice = choose(
            "Three ways present themselves. A moss covered stair spirals down "
            "into the dark. A fisherman's skiff bobs beside a half drowned "
            "canal. And an old diver's bell hangs from a crane, its brass "
            "dripping and waiting.",
            [
                ("stairs", "Take the mossy stair down"),
                ("skiff", "Row the skiff into the canal"),
                ("bell", "Climb into the diving bell"),
            ],
        )
        if choice == "stairs":
            self.courage += 1
            return "stairs"
        if choice == "skiff":
            return "canal"
        return "bell"

    def stairs(self):
        print(wrap(
            "The stair is slick and the light dies quickly. Halfway down, your "
            "foot skids and you catch yourself on a carved handrail. Set into "
            "the wall beside you is a dry niche, and inside it, miraculously, a "
            "sealed brass lantern and a single dry page torn from some logbook."
        ))
        choice = choose(
            "The page reads: '...the Archive breathes with the tide. What the "
            "water gives, the water means to take back...'",
            [
                ("take", "Take the lantern and the page"),
                ("leave", "Leave them and climb on carefully"),
            ],
        )
        if choice == "take":
            self.take("lantern")
            self.pages += 1
            print(wrap("You pocket the page. The lantern's flame burns steady and blue."))
        else:
            self.courage += 1
            print(wrap("You trust your hands and your luck instead."))
        return "gate"

    def canal(self):
        print(wrap(
            "The skiff glides over drowned streets. Rooftops pierce the water "
            "like islands. On one, a crow watches you, something bright in its "
            "beak. As you pass beneath a stone arch, the bright thing drops: a "
            "small iron key, cold as the deep."
        ))
        self.take("iron key")
        print(wrap("You fish the iron key out of the canal. The crow caws once, almost like laughter."))
        print()
        print(wrap(
            "Ahead, the canal forks. Left, toward a bell tower whose bell hangs "
            "silent and green. Right, toward a whirlpool turning slowly around "
            "a submerged doorway."
        ))
        choice = choose(
            "Which way do you row?",
            [
                ("tower", "Left, to the bell tower"),
                ("door", "Right, to the submerged doorway"),
            ],
        )
        if choice == "tower":
            return "tower"
        self.courage += 1
        return "gate"

    def bell(self):
        print(wrap(
            "The bell sinks with a groan of chain. Through the thick glass you "
            "watch the city slide past: drowned markets, a cathedral of kelp, "
            "fish drifting through broken windows like slow birds."
        ))
        print()
        print(wrap(
            "On the bell's floor, left by some earlier diver, you find a "
            "waterproof satchel. Inside: a coil of rope and a wax sealed flask "
            "labeled in a careful hand, 'air, in case'."
        ))
        self.take("rope")
        self.take("air flask")
        print(wrap("You take the rope and the flask. The bell settles onto the silt outside a great bronze door."))
        return "gate"

    def tower(self):
        print(wrap(
            "You tie the skiff to the bell tower and climb. The bell is huge, "
            "green with age, and beneath it a keeper's nook: a dry shelf, a "
            "brass lantern sealed against the damp, and a page of the keeper's "
            "log."
        ))
        self.take("lantern")
        self.pages += 1
        print(wrap(
            "The log page reads: 'Rang the bell at the turning of the tide, as "
            "always. The Archive keeper says the sound reminds the water whose "
            "house it is visiting.'"
        ))
        print(wrap("From the tower you can see a stone causeway, exposed by the low tide, running straight to the Archive gate."))
        return "gate"

    def gate(self):
        print()
        print(wrap(
            "You stand before the bronze door of the Sunken Archive. It is "
            "taller than three men and carved with a single sentence: "
            "'KNOCK, AND THE WATER WILL ANSWER.'"
        ))
        options = [("knock", "Knock on the bronze door")]
        if self.has("iron key"):
            options.append(("key", "Try the iron key in the great lock"))
        if self.has("rope"):
            options.append(("rope", "Climb the carved face with the rope"))
        options.append(("wait", "Sit and wait for the tide to decide"))
        choice = choose("The door has no handle. The tide is already turning somewhere above you.", options)

        if choice == "key":
            print(wrap(
                "The iron key turns like it was cut yesterday. The door sighs "
                "open on darkness and the smell of dry paper, impossible and "
                "wonderful."
            ))
            return "hall"
        if choice == "rope":
            self.courage += 1
            print(wrap(
                "The carvings make fine handholds. At the top you find a vent "
                "the builders left for air and light, and you squeeze through, "
                "dropping softly into darkness."
            ))
            return "hall_dark" if not self.has("lantern") else "hall"
        if choice == "wait":
            print(wrap(
                "You sit. The water rises an inch, then another. It pools around "
                "the door, climbs the carving, and, as if remembering an old "
                "agreement, the door swings inward on the pressure of the tide "
                "itself."
            ))
            return "flooded_hall"
        # knock
        print(wrap(
            "Your knock booms through the bronze. Something on the other side "
            "knocks back, once, politely. Then the door opens a hand's width, "
            "and a voice like wet pages says: 'A riddle for entry, as always. "
            "I speak without a mouth and hear without ears. I have no body, "
            "but I come alive with wind. What am I?'"
        ))
        answer = input("> ").strip().lower()
        if "echo" in answer:
            print(wrap("'Correct,' says the voice, with what might be respect. The door swings wide."))
            self.pages += 1
            return "hall"
        print(wrap("'Wrong,' the voice sighs, 'but honest.' The door opens anyway. 'Few even try.'"))
        self.courage += 1
        return "hall"

    def hall_dark(self):
        print(wrap(
            "It is utterly dark inside. You can hear water dripping and, "
            "somewhere, the slow turning of pages. Without a light, going "
            "further is a gamble."
        ))
        choice = choose(
            "Do you press on by touch, or retreat to the gate?",
            [
                ("press", "Press on, hands on the shelves"),
                ("retreat", "Retreat to the gate"),
            ],
        )
        if choice == "retreat":
            return "gate"
        print(wrap(
            "Your fingers find shelf after shelf of dry books. Then a railing. "
            "Then, where the railing ends, a drop you almost step into. You "
            "freeze, heart hammering, and inch back to safety. The dark keeps "
            "its secrets for now."
        ))
        self.courage += 1
        return "hall"

    def flooded_hall(self):
        print(wrap(
            "The hall beyond is flooded to your knees, and rising. Shelves "
            "stand like islands in black water. Something pale drifts between "
            "them: pages, hundreds of loose pages, floating like lilies."
        ))
        if self.has("air flask"):
            print(wrap(
                "You uncork the wax sealed flask and breathe deep of its "
                "impossible air. Your head clears. You wade steadily toward "
                "the reading room at the hall's heart."
            ))
            return "reading_room"
        print(wrap(
            "The water is cold and the current is sly. Halfway across, the "
            "floor drops away beneath you."
        ))
        return "ending_swept"

    def hall(self):
        print()
        if self.has("lantern"):
            print(wrap(
                "Your lantern lifts a circle of gold out of the dark: the "
                "great hall of the Archive, dry as bone, shelves rising like "
                "cliffs. A reading room waits at its heart, lit by a single "
                "green lamp that has burned, somehow, for a thousand years."
            ))
        else:
            print(wrap(
                "You feel your way into the great hall. A green lamp burns at "
                "its heart, in a reading room, lit somehow for a thousand "
                "years. You walk toward the light."
            ))
        return "reading_room"

    def reading_room(self):
        print()
        print(wrap(
            "The Tide Codex lies open on a lectern, chained with a chain of "
            "small silver bells. Its pages turn by themselves, slowly, as if "
            "read by the tide. The Keeper steps out from between the shelves: "
            "tall, courteous, and only mostly there."
        ))
        print()
        print(wrap(
            f"'{self.name},' says the Keeper, 'you may have one thing. The "
            "Codex, and the power to command the waters. Or one true answer, "
            "to any question, which I will speak plainly. Or,' and here the "
            "Keeper almost smiles, 'you may simply read here until the tide "
            "turns, and take nothing but what you remember.'"
        ))
        print()
        if self.pages:
            print(wrap(
                f"You have gathered {self.pages} loose page(s) of the Archive's "
                "own log on your way down. The Keeper glances at them. 'Ah. "
                "You read as you go. Then you already know the tide always "
                "collects its debts.'"
            ))
        choice = choose(
            "The tide is turning. Choose.",
            [
                ("codex", "Take the Tide Codex"),
                ("answer", "Ask one true question"),
                ("read", "Just read until the tide turns"),
            ],
        )
        if choice == "codex":
            return "ending_codex"
        if choice == "answer":
            return "ending_answer"
        return "ending_reader"

    # ------------------------------------------------------------------
    # Endings
    # ------------------------------------------------------------------

    def ending_codex(self):
        print()
        if self.courage >= 3:
            print(wrap(
                "You lift the Codex, and the bells chime, and the water "
                "outside goes still, listening. You have been brave at every "
                "step of the way down, and the book knows it. It opens to a "
                "page with your name already written in it."
            ))
            print(wrap(
                "You walk out through the bronze door carrying the tide "
                "itself, and the flooded city rises, street by street, to "
                "meet the sun. What you rebuild with it is another story."
            ))
            return "ENDING: THE TIDE KEEPER (best ending)"
        print(wrap(
            "You lift the Codex, and the bells scream. The water outside "
            "answers all at once. The Keeper only shakes its head: 'It is "
            "not enough to want the power. You have to have carried "
            "yourself like its keeper all the way down.'"
        ))
        print(wrap(
            "The tide takes the Archive back in a single breath, and it "
            "takes you with it, out through the harbor gate, and deposits "
            "you, soaked and gasping and alive, on the harbor steps. The "
            "Codex stays below. Perhaps it is waiting for you to come back "
            "braver."
        ))
        return "ENDING: THE TIDE'S WARNING"

    def ending_answer(self):
        print()
        question = input("Ask your one true question aloud: ").strip()
        print()
        print(wrap(
            "The Keeper listens to your question the way deep water listens "
            "to rain. Then it answers, plainly and completely, and the "
            "answer is exactly true, and exactly enough, and it is yours "
            "alone, so this story will not repeat it."
        ))
        print(wrap(
            "You climb back to the harbor as the tide returns, carrying "
            "nothing but the answer, which weighs nothing and changes "
            "everything."
        ))
        return "ENDING: THE TRUE ANSWER"

    def ending_reader(self):
        print()
        print(wrap(
            "You read. Histories of sunken kings, star charts corrected by "
            "drowned astronomers, letters never sent. When the first water "
            "curls around the lectern, the Keeper touches your shoulder "
            "and points you, almost fondly, to the door."
        ))
        print(wrap(
            "You surface with a head full of other people's centuries. Of "
            "everyone who ever went down to the Archive, you are the only "
            "one who came back rich."
        ))
        return "ENDING: THE READER (quiet best ending)"

    def ending_swept(self):
        print()
        print(wrap(
            "The current takes your feet. For one long moment you are part "
            "of the flood, tumbling past shelves and centuries, and then "
            "the Archive, which has its own manners, sets you gently on "
            "the harbor steps as the tide withdraws."
        ))
        print(wrap(
            "You came home with empty hands and a story nobody believes. "
            "The Archive is still down there. The tide turns twice a day."
        ))
        return "ENDING: SWEPT ASHORE"

    # ------------------------------------------------------------------

    SCENES = {
        "intro": intro,
        "harbor": harbor,
        "stairs": stairs,
        "canal": canal,
        "bell": bell,
        "tower": tower,
        "gate": gate,
        "hall": hall,
        "hall_dark": hall_dark,
        "flooded_hall": flooded_hall,
        "reading_room": reading_room,
        "ending_codex": ending_codex,
        "ending_answer": ending_answer,
        "ending_reader": ending_reader,
        "ending_swept": ending_swept,
    }

    def play(self):
        scene = "intro"
        while True:
            result = self.SCENES[scene](self)
            if isinstance(result, str) and result.startswith("ENDING:"):
                print()
                print("=" * WIDTH)
                print(result.center(WIDTH))
                print("=" * WIDTH)
                print(wrap("Thanks for playing The Sunken Archive."))
                return
            scene = result


def main():
    try:
        Game().play()
    except (EOFError, KeyboardInterrupt):
        print("\nThe tide waits for no one. Farewell.")
        sys.exit(0)


if __name__ == "__main__":
    main()
