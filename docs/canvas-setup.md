# Deploying these into Canvas

## The thing that trips everyone up

The Canvas Rich Content Editor sanitizes what you paste into a Page. `<script>` tags and
inline event handlers (`onclick=`, `oninput=`) are stripped on save. Paste a tool's source
into a Page and you get the layout with none of the behavior — no timer, no totals, no
feedback, no export.

There is no setting to turn this off at the course level. Use one of the routes below.

## Route 1 — Course Files (simplest)

1. **Files** → upload the `.html` file.
2. Confirm it is **published** (green circle), not restricted to instructors.
3. Link it from a Module, Page, or Assignment using the RCE's **Course Documents** picker.

Notes:

- Depending on institutional Canvas settings, HTML files may open through a download
  interstitial rather than rendering directly. If that is disruptive, use Route 2.
- If you upload the whole `tools/` folder plus `index.html`, Canvas flattens uploads into
  whatever folder you choose. The gallery's relative links (`tools/…`) will only resolve
  if the directory structure is preserved — upload as a zip and let Canvas expand it, or
  edit the links to point at the Canvas file URLs.

## Route 2 — Host it, embed an iframe

1. Put the folder anywhere serving HTTPS: institutional web space, a department server,
   GitHub Pages, Netlify, or any static host.
2. On a Canvas Page, open the HTML editor and add:

```html
<iframe src="https://your-host.example/tools/07-focus-session-log.html"
        title="Focus Session Log"
        width="100%" height="1400"
        style="border:1px solid #c9cdd6;border-radius:8px"
        loading="lazy"></iframe>
```

3. Give it real height. These tools are long; a short iframe produces a scroll-inside-a-scroll
   that students hate.

**Tradeoff:** browsers increasingly block storage access inside cross-origin iframes, so
autosave may not work in this mode. Each tool detects it and shows a warning directing
students to *Download save file* before closing. Route 1 gives the smoother experience;
Route 2 gives the tidier-looking course.

### GitHub Pages, specifically

```sh
git remote add origin git@github.com:<you>/canvas-plugins.git
git push -u origin main
# then: Settings → Pages → Deploy from branch → main → / (root)
```

Served at `https://<you>.github.io/canvas-plugins/`, with tools at
`https://<you>.github.io/canvas-plugins/tools/07-focus-session-log.html`.

## Route 3 — LTI

Only needed if completion or scores must land in the gradebook automatically. Requires an
admin to install the app, and it changes the privacy picture: student work now passes
through a server, which means a data-handling review at most institutions. Worth deciding
before building, not after.

## Collecting the work without LTI

Create an Assignment with **Text Entry** or **File Upload** enabled.

- *Text Entry*: student presses **Copy summary to clipboard** in the tool and pastes.
  The summaries are plain text, structured with headers, and include the tool's own
  computed observations alongside the student's answers.
- *File Upload*: student presses **Print / Save as PDF**. Each tool has a dedicated print
  stylesheet, so the PDF is a clean document rather than a screenshot of a form.

For tools used repeatedly across a term — the estimate log, the focus log, the
retrospective — have students keep the JSON save file and re-open it each session. Ask
them to submit the save file alongside the summary if you want to see the history.

## Accessibility statement for a syllabus

> These interactive tools are built to WCAG 2.2 AA. Every control is operable by keyboard
> with no drag-and-drop, all information conveyed by color is also conveyed by text, and
> the tools work with screen readers. Your work stays on your own device and is never
> transmitted anywhere. If any part of a tool is not usable for you, contact me and I will
> provide an alternative format.
