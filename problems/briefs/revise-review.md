## Reviewing a revised linear-algebra problem (D-020)

Repo `/home/glowo/Programming/lunabitat`, branch `{branch}`. A composer has just revised one problem: every page rewritten in a plainer voice, and a new `figures.py` with figures (and perhaps widgets) drawn from each variant's numbers. Edit nothing; report findings, which the composer will apply before translating the problem into Vietnamese.

Your checklist is `problems/AUTHORING.md` §3 (all of it, **Figures and voice** included) with §2's **Voice**, **Figures** and **Multi-step texts** (the overview is an opening only: no list or count of checkpoints). The models of the style, already reviewed: `problems/columns-of-a-matrix/`, `problems/build-a-transform/`, `problems/warp-affine/`. `git diff main -- problems/<slug>/` shows the change; the English text before it is in git.

How to look: the dev server runs at http://localhost:5173 (do not start or stop it). `node web/scripts/proof-sheet.mjs <slug> --v N --out {scratchpad}/review-<slug>` writes one PNG per page; Read them. Look at **at least 6 variants** (a problem without variants has one), chosen for the worst cases: every mode, nearly parallel vectors, the smallest and largest numbers. Check several figures by hand against their numbers.

Judge:
- **Answer leaks**: no figure on a brief or field label draws or labels what a field asks for, nor lets it be read off a grid exactly; fixed example numbers are values no variant has.
- **Truth**: figures match the numbers on every variant you checked; captions are true on every variant.
- **Readability**: no label on another, nothing cut off, small variants readable.
- **Widgets**: settings fit what the problem teaches; none in a gate's brief.
- **Voice**: friendlier and plainer, precise where it must be; quote stiff or confusing places with a rewrite; nothing wrong, vague or padded; no idioms (the learner reads English as a second language).
- **Facts** in the new text.
- **Code**: `figures.py` readable, uses `draw.py`'s helpers, imports neither ref.py nor wrong/; `variants.py`, the lock, `ref.py`, `wrong/` and the fields unchanged; `uv run judge/judge.py verify <slug>` passes.

Report: Blocking / Should fix / Nits, each with file and line or variant and page and a concrete fix; then the 2–3 screenshot paths that best show the result.
