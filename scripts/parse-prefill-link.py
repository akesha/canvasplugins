#!/usr/bin/env python3
"""
Turn a Google Forms pre-filled link into the GOOGLE_FORM config block for index.html.

Usage
-----
1. Build the Google Form with questions matching the request form in index.html.
2. In the form editor: More (three dots) -> Get pre-filled link.
3. Answer every question with its OWN KEY from the list below — type the literal
   word `stuck` into the "where do students get stuck" question, `email` into the
   email question, and so on. For the two checkbox questions, tick any single box;
   the script only needs the entry id, not the value.
4. Press "Get link", copy it, and run:

       python3 scripts/parse-prefill-link.py 'PASTE_THE_LINK_HERE'

   or run it with no arguments and paste when prompted.

5. Paste the printed block over the GOOGLE_FORM object near the top of the
   <script> in index.html.

Keys
----
name email course size stuck artifact current types when who date flags notes
"""

import re
import sys
from urllib.parse import urlparse, parse_qsl

KEYS = ["name", "email", "course", "size", "stuck", "artifact", "current",
        "types", "when", "who", "date", "flags", "notes"]

# The two checkbox questions can't be answered with their key, so they are
# detected by the option text instead. These must stay in sync with index.html.
TYPE_OPTIONS = {
    "practice with feedback", "data or dataset explorer", "simulation or model",
    "planning or structuring tool", "writing or argument tool",
    "case or scenario walkthrough", "self-assessment or reflection",
    "group or team tool", "instructor-side tool", "not sure yet",
}
FLAG_OPTIONS = {
    "needs to report into the canvas gradebook (lti)",
    "students will mostly use phones",
    "must work with no internet connection",
    "known screen reader or assistive tech users in the class",
    "needs a language other than english",
    "i have data or content to load into it",
}


def main() -> int:
    link = sys.argv[1] if len(sys.argv) > 1 else input("Paste the pre-filled link:\n").strip()
    if not link:
        print("No link given.", file=sys.stderr)
        return 1

    parsed = urlparse(link)
    if "docs.google.com" not in parsed.netloc:
        print(f"That does not look like a Google Forms link (host: {parsed.netloc or 'none'}).",
              file=sys.stderr)
        return 1

    base = f"{parsed.scheme}://{parsed.netloc}{parsed.path}"
    base = re.sub(r"/(edit|viewform)?$", "/viewform", base)

    found = {}
    unmatched = []
    for raw_key, value in parse_qsl(parsed.query, keep_blank_values=True):
        if not raw_key.startswith("entry."):
            continue
        entry_id = raw_key[len("entry."):]
        # date questions arrive as entry.123_year / _month / _day
        if re.search(r"_(year|month|day|hour|minute)$", entry_id):
            unmatched.append((entry_id, value, "date/time question — make it a short answer instead"))
            continue
        slug = value.strip().lower()
        if slug in KEYS and slug not in found:
            found[slug] = entry_id
        elif slug in TYPE_OPTIONS and "types" not in found:
            found["types"] = entry_id
        elif slug in FLAG_OPTIONS and "flags" not in found:
            found["flags"] = entry_id
        else:
            unmatched.append((entry_id, value, "answer text did not match a key"))

    print("\n/* paste this over the GOOGLE_FORM object in index.html */")
    print("var GOOGLE_FORM = {")
    print(f'  action: "{base}",')
    print("  entries: {")
    for i, key in enumerate(KEYS):
        comma = "," if i < len(KEYS) - 1 else ""
        print(f'    {key}:"{found.get(key, "")}"{comma}')
    print("  }")
    print("};\n")

    missing = [k for k in KEYS if k not in found]
    if missing:
        print("Not matched (these fields will simply be left out of the prefill):")
        print("  " + ", ".join(missing))
    if unmatched:
        print("\nParameters in the link that were not used:")
        for entry_id, value, why in unmatched:
            shown = value if len(value) <= 30 else value[:27] + "..."
            print(f"  entry.{entry_id} = {shown!r}  ({why})")
    if not missing and not unmatched:
        print("Every key matched cleanly.")

    print("\nReminder: the checkbox OPTION TEXT in the Google Form must match "
          "index.html exactly, or Google drops the value silently.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
