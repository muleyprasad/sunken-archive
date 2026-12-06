# The Sunken Archive

A command line "choose your own adventure" game in Python, built with an AI
coding assistant for **MLH Global Hack Week: Open Source Week**, challenge:
*Use GitHub Copilot to Build a Simple Application*.

## The game

Beneath the flooded city of Vess lies the Sunken Archive, a library that sank
in a single night. At low tide, the way down opens for a few hours. Reach the
Tide Codex, and choose what to take from the deep.

- Three different routes down (mossy stair, skiff canal, diving bell), each
  with different items and lore
- Inventory and a hidden courage score that change how scenes play out
- A riddle at the bronze door (answer it, or find another way in)
- Five endings, including two "best" endings that depend on how you played

## Run it

```bash
python3 adventure.py
```

No dependencies. Python 3.8+.

## How it was built

The game was drafted, structured, and debugged with the help of an AI coding
assistant: scene graph as a state machine (`Game.SCENES`), one method per
scene returning the next scene name, endings returned as sentinel strings.
Two scripted playthroughs (every route, every ending) were run to verify the
full graph before publishing.

## License

MIT
