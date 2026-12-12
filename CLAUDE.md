# Chesscape

A single-player chess roguelike built with Python and pygame. The player is held captive and plays a series of increasingly difficult AI opponents ("bosses"). Each boss has a **gimmick**: special pieces of its own, or strange things happening on the board (for example, squares that change, extra rules, or pieces that move unusually). Beating a boss gives the player an **ability or unlock** they keep for later fights. Beating the final boss means the player **escapes**.

**Current stage: very early.** The goal right now is a correct, playable game of standard chess. Bosses, abilities and progression come after that. Don't build gimmick features until the core rules and the AI foundation in the roadmap below are done, unless the user asks for them.

## Running and tooling

The project uses **uv** (it was migrated from Poetry and a committed `venv/` in Dec 2026).

```bash
uv sync                               # create .venv and install deps (Python 3.12, pinned in .python-version)
uv run python -m chess_game.main      # run the game. Must be run from the repo root.
uv run pytest                         # tests (none exist yet; put them in tests/)
uv run black chess_game               # format
uv run mypy chess_game                # type-check
```

- `pyproject.toml` has `[tool.uv] package = false`: the project isn't installed as a package. `python -m chess_game.main` works because the repo root is on `sys.path`.
- **Run from the repo root.** Sprite paths are relative to it (`chess_game/data/sprites/...`).
- **Imports must always be fully qualified:** `from chess_game.piece import Piece`, never `from piece import Piece`. Mixing the two styles loads a module twice, which gives two different `Piece` classes and breaks `isinstance` checks. This bug has happened before.
- Python 3.12 is pinned because pygame 2.6.1 wheels may not exist for newer Pythons (the system Python is 3.14). If you move to a newer Python, consider `pygame-ce`.
- `uv.lock` should be committed once `uv sync` has generated it.

## Code layout

```
chess_game/
  main.py            pygame window plus the event loop. Handles click-to-select / click-to-move, highlights, turn text.
  board.py           Board: 8x8 dict[Position, Square], turn, move history, move_piece(), setup_standard_board(). Also the Move dataclass.
  square.py          Square: one cell. Holds its pygame Rect, colours, highlight flag and the piece on it. Draws itself and its piece.
  piece.py           Piece base class: name, colour, piece_type, player_piece, value, sprite, has_moved, square.
                     get_moves(board) -> list[Square] is overridden by subclasses.
  pieces/            Pawn, Rook, Knight, Bishop, Queen, King: one subclass each. Each loads its sprite and implements get_moves.
  position.py        Frozen dataclass Position(x, y) with in_bounds() and direction helpers (forward, backward, left, right, up_left, ...).
  utils.py           CELL_SIZE=100, BOARD_SIZE=800, PNG_SCALE_FACTOR, get_square_from_mouse, and
                     collect_moves_in_direction(): the sliding-move helper used by rook, bishop and queen.
  game_types.py      Enums: Colour (RGB values), SquareColour, PieceType. DirectionFunction type alias.
  piece_set.py       PieceSet: a list of pieces plus validate_set() (standard 8/2/2/2/1/1 counts). Not used yet.
  piece_inventory.py PieceInventory: unlocked and locked pieces, meant for progression. Not used yet.
                     Note that unlock_piece() raises if the piece isn't in locked_pieces.
  data/sprites/      PNG sprites: chess_piece_2_{white,black}_{pawn,rook,knight,bishop,queen,king}.png
```

### Coordinate and side conventions (important)

- `Position(x, y)`: `x` is the column (0–7, left to right) and `y` is the row (0–7, **top to bottom**). `y = 0` is the top of the screen.
- The **player is always White, at the bottom** (rows 6–7). The **AI is Black, at the top** (rows 0–1). White moves first.
- Direction names are relative to the player facing up: `forward()` means `y - 1`.
- Pawn direction depends on `piece.player_piece`, not on colour. Player pawns move up and AI pawns move down. Keep it this way: the game always shows the player at the bottom.
- Movement logic is written as lists of `DirectionFunction` lambdas `(Position, Optional[int]) -> Position`. Sliding pieces pass these to `collect_moves_in_direction`. New or odd pieces should reuse this pattern where they can.

### How a turn works today

In `main.py`, clicking your own piece calls `piece.get_moves(board)` and highlights the squares it returns. Clicking a highlighted square calls `board.move_piece(from, to)`. That function handles captures, sets `has_moved`, records a `Move` in `move_history` and switches the turn. Both sides are human-controlled: there's no AI yet. **Moves aren't checked for legality**: a move can leave your own king in check.

## Known issues (from the Dec 2026 review)

Fix these as you go. Tick them off or delete them once they're done.

- [x] **A pawn on the last rank crashed the game.** Fixed: `Board.get_square` and `get_piece` now return `None` for off-board positions, and `is_empty`, `is_enemy` and `move_piece` handle that safely. `place_piece` still raises on an off-board position, on purpose: placing a piece off the board is a programming error.
- [ ] `Piece.get_moves` does `return NotImplementedError`. It should `raise NotImplementedError`.
- [ ] The game loop has no `pygame.time.Clock().tick(60)`, so it runs at 100% CPU.
- [ ] `Piece.draw` rescales the sprite every frame. Scale it once when it loads.
- [ ] The turn text is drawn in white over a light square, so it's hard to read.
- [ ] `Board.move_piece` prints the whole move history on every move (debug output).
- [ ] `move_history` is a `dict[int, Move]` with a counter. A `list[Move]` would be simpler.
- [ ] `Board.cell_size` and `utils.CELL_SIZE` are the same value defined twice.
- [ ] Unused `import pygame` / `Tuple` lines in `pieces/*.py`.
- [ ] The `# pretty sure this is wrong` comment at `board.py` (`piece_captured=captured_piece`) is wrong itself: that line is correct. Remove the comment.

## Roadmap

Work roughly in this order. Each phase should end with the game runnable and the tests passing.

### Phase 0: Housekeeping (mostly done)
- [x] Move from Poetry and the committed `venv/` to uv. Untrack `venv/`, `__pycache__/` and `poetry.lock`.
- [x] Make all imports fully qualified (`chess_game.*`).
- [x] Run `uv sync` and commit `uv.lock`.
- [ ] Fix the quick bugs in "Known issues" above.

### Phase 0.5: Tooling, CI and logging (planned; start after the Known issues bugs are fixed)
The user wants this in place before making bigger changes on feature branches. **The user is setting this up themselves** (their first time configuring ruff and CI), so Claude guides and reviews: explain the options and why, don't write the config for them.
- **Ruff for linting and formatting.** Add `ruff` to the dev group. Use `ruff format` in place of `black`, and drop `black` once ruff is in. Configure it in `pyproject.toml` (`[tool.ruff]`, target py312, a sensible rule set to start with, e.g. `E`, `F`, `I` for import sorting, `B`, `UP`, then grow it). Expect a first pass to flag unused imports (`pygame`, `Tuple` in the piece files) and `List`/`Optional` → `list`/`X | None`. Keep that first cleanup as its own commit.
- **mypy** is already a dev dependency. Get it passing, or close (start non-strict), and add a `[tool.mypy]` section.
- **CI with GitHub Actions** (`.github/workflows/ci.yml`). On push to `main` and on pull requests: `astral-sh/setup-uv`, `uv sync --locked`, `uv run ruff check`, `uv run ruff format --check`, `uv run mypy chess_game` and `uv run pytest`. Run pytest headless (`SDL_VIDEODRIVER=dummy`). Note that pytest exits with code 5 when it finds no tests, so either add a first test or allow that until tests exist.
- Optional: **pre-commit hooks** (ruff check and format) so problems are caught before a push. Also consider branch protection on `main` that requires CI to pass.
- **Better console logging.** Replace the `print` debugging (e.g. `Board.move_piece` printing the whole history) with Python's `logging` module:
  - set up one logger in `main.py` with a clear format (time, level, module, message), with the level controlled by an env var or flag (e.g. `CHESSCAPE_LOG=DEBUG`)
  - use `logger = logging.getLogger(__name__)` in each module, with `debug` for moves and `warning` for rejected or invalid actions (e.g. the `# some log here eventually` spot in `Board.move_piece`)
  - catch unhandled exceptions in the game loop and log them with a full traceback (`logger.exception`) before exiting
  - optional: a log file as well as the console, and quietening the pygame banner (`PYGAME_HIDE_SUPPORT_PROMPT=1`)
  - this is game code, so the user writes it and Claude reviews

### Phase 1: Complete, correct chess rules
- **Legal-move filtering.** Keep `get_moves` as pseudo-legal move generation. Add a board-level `legal_moves(piece)` that tries each move, checks whether the mover's own king is attacked, and undoes the move. This needs:
  - `is_square_attacked(pos, by_colour)`
  - `make_move` / `undo_move` (extend `Move` with what undo needs: captured piece, the previous `has_moved`, any special-move info)
- Check detection, **checkmate** and **stalemate**, plus a game-over screen.
- **Castling** (king and rook not moved, squares between empty, king not in check and not passing through or landing on an attacked square).
- **En passant** (use the last `Move` in the history).
- **Promotion** (start with auto-queen, add a choice UI later). This also fixes the last-rank crash.
- Optional: the 50-move rule and threefold repetition.
- **Write pytest tests for the rules** in `tests/`. They need a way to set up arbitrary positions. A small FEN-like helper or a `Board.from_dict` makes that easy.

### Phase 2: Separate game state from rendering
This is needed before the AI. Right now `Square` and `Piece` hold pygame `Rect`s and `Surface`s, and `Board` builds pygame objects in its constructor. The AI has to copy and search a very large number of positions, so:
- Make the board model pure data (for example `dict[Position, Piece]` or an 8x8 array, plus turn, castling rights, en passant square and history), importable and testable without pygame.
- Move drawing into a renderer or view layer (`render.py` or similar). Load and scale sprites once, in a sprite cache keyed by `(colour, piece_type)`, not on each piece instance.
- `main.py` becomes the input, model and render loop.

### Phase 3: AI opponent
- Start with a random legal move, then greedy capture, then minimax with alpha-beta and a material evaluation (`Piece.value` already exists). Add piece-square tables later.
- The AI plays Black. Run it after the player's move, maybe with a short delay so the move is visible.
- Make the difficulty configurable (search depth, randomness, evaluation terms) so later bosses can be "progressively harder".

### Phase 4: Gimmick framework (bosses and special pieces)
Design this so new bosses plug in without special cases in `Board`:
- **Special pieces** are new `Piece` subclasses with custom `get_moves`. Give pieces optional hooks too: `on_move`, `on_capture`, `on_captured`, `on_turn_start`.
- **Board effects / boss rules** are objects with hooks such as `on_turn_start(board)`, `on_move(board, move)` and `modify_moves(piece, moves)`, plus maybe custom square states (blocked, lava, portal...). `Square` may need a `state` or `effect` field in the pure model.
- A **Boss/Encounter definition** combines its starting setup (it may not be the standard layout: `PieceSet.validate_set` covers the standard set only), its rule effects, its AI difficulty and the reward it grants.
- The AI search must call the same hooks, or it will misjudge gimmick positions. That's one more reason for Phase 2.
- `is_square_attacked` and legal-move code should use each piece's own move generation, so custom pieces give check correctly.

### Phase 5: Progression and campaign
- Player abilities and unlocks (`PieceInventory` is the start of this). Abilities could be one-off powers (undo a move, swap two pieces) or permanent upgrades (a special piece added to the army).
- Encounter sequence, a screen between fights for choosing rewards, the final boss and the escape ending.
- Saving and loading progress.

## Working notes for agents
- **No Claude attribution in git.** Never add `Co-Authored-By: Claude` trailers, "Generated with Claude Code" lines or any other AI attribution to commit messages or PR descriptions.
- **The user writes the code; Claude reviews.** This is a project for keeping the user's own coding skills sharp. By default, don't implement features or fixes. Instead, explain what needs doing and why, point to the relevant files and lines, suggest an approach and edge cases, and review the user's changes when they're done. Write code only when the user asks. Small housekeeping (keeping this file up to date, trivial mechanical edits the user asks for) is fine to offer to do. Tooling the user wants to learn, like ruff, mypy and CI, they set up themselves.
- Keep changes incremental and the game runnable. Check with `uv run python -m chess_game.main` (with `SDL_VIDEODRIVER=dummy` for a headless smoke test) and `uv run pytest`.
- Update this file when you finish roadmap items or change conventions. It's the handoff record between sessions.
