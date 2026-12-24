# site-rich

Photo heroes and fuller content blocks for brichaus.com, matching hoa.brichaus.com.

- `rich.css`: styles for `.hs` blocks, plus one photo per page hero (by GHL section id).
- `build.py`: copy source. `python3 build.py <commit>` writes `blocks/*.html` with the CSS pinned to that commit.
- `blocks/`: one Custom Code element per page. `AFTER` in `build.py` names the section each one follows.

To remove a block, delete its section in the GHL builder; the page returns to its earlier look.
