# Interactive Canvas Plugins

A gallery page for faculty, plus eleven working interactive tools that drop into a Canvas
course. Everything is plain HTML, CSS and vanilla JavaScript in a single file per tool —
no build step, no dependencies, no server, no data collection.

## Layout

```
index.html                  The gallery page: examples, ideas, Canvas setup, request form
tools/                      The eleven tools, one self-contained HTML file each
  01-weekly-schedule.html
  02-semester-workflow-graph.html
  03-prioritizing-matrix.html
  04-smart-goal-okr.html
  05-task-decomposition.html
  06-estimate-calibration.html
  07-focus-session-log.html
  08-sprint-board.html
  09-backward-deadline-planner.html
  10-team-coordination.html
  11-retrospective.html
docs/
  canvas-setup.md           How to deploy into Canvas, and why pasting into a Page fails
  screenshot-top.png        Gallery page, above the fold
  screenshot-fullpage.png   Gallery page, full height
```

`index.html` links each card to `tools/<file>.html` with a relative path, so the folder
works as-is from disk, from a static host, or from Canvas Files — as long as the
`tools/` directory travels with it.

## Running it locally

Open `index.html` in a browser. That is the whole thing.

If you want a local server (needed only if you later add fetch-based features):

```sh
python3 -m http.server 8000
# then visit http://localhost:8000/
```

## Editing

Each tool is one file with three parts in order: a `<style>` block, the markup, and a
`<script>` block. Tools 4 through 11 share a small utility module at the top of their
script, exposed as `TMW` — storage guards, date maths, number formatting, the vague-word
detector, and the save/load/print/copy wiring. It is duplicated into each file
deliberately: that is the price of every tool being independently portable, and it means
editing one tool can never break another.

`index.html` is standalone and shares nothing with the tools.

### House rules these follow

Worth keeping if you extend them, since together they are what makes the set usable in a
real course:

- **One file, no dependencies.** No CDN, no npm, no framework. It has to still work in
  five years and on a phone with no signal.
- **Nothing leaves the device.** `localStorage` only, always wrapped in a try/catch —
  Canvas iframes can block it, and every tool detects that and tells the student to use
  the save file instead of silently losing work.
- **WCAG 2.2 AA.** Keyboard operation for everything, no drag-and-drop anywhere, visible
  focus, 44px targets, `aria-live` announcements, colour never the only signal, and
  `prefers-reduced-motion` honored.
- **Print is a first-class output.** Every tool has a `@media print` block that strips the
  controls and lays the work out as a submittable document.
- **Four exports.** Print/PDF, copy-summary-as-text, download JSON, reopen JSON.
- **A worked example.** One button that fills the tool with a realistic completed case.
- **Feedback, not scoring.** Tools respond to what the student entered. They never assign
  points, so there is nothing to game.

## Deploying

See `docs/canvas-setup.md`. Short version: do **not** paste a tool's source into a Canvas
Page — the Rich Content Editor strips `<script>` tags and you get dead layout. Upload the
files to Course Files, or host them and embed an iframe.

## The request form

The form at the bottom of `index.html` submits nothing. It formats the answers into plain
text and either copies them to the clipboard or hands them to the user's mail client via
`mailto:`. If the request exceeds the practical `mailto:` length it falls back to copying.

The destination address is hardcoded as `akesha@gmail.com` in three places in
`index.html` — the note above the form, the `#btn-mail` handler, and the copy
confirmation message. Change all three together.

## Wiring in a new tool

1. Add the file to `tools/`, numbered.
2. Copy an existing `<article class="tool">` block in `index.html`, change the number,
   title, description, the two `<dl>` entries, the chips, and the `href` in the foot link.
3. Update the count in the `<h2>` and in the masthead jump link ("See the 11 working
   examples").

## License

No license file. These were built for a specific course; decide what you want before
publishing publicly.
