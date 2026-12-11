---
name: extraction-and-quoting
description: How to extract committee-paper text and build quotes that pass verify_history.py first time; table quirks and where tables sit
metadata:
  type: feedback
---

Build quotes programmatically, never by hand: a scratch builder in outputs/.committee/ loads each
plain.txt, splits on form feed, drops a trailing empty chunk, collapses whitespace, and slices each
quote between a start anchor and an end anchor. Asserting the anchors are found makes every quote verbatim.
**Why:** first run passed the verifier with every quote once the anchors were right; hand-typed quotes fail on glyphs.
**How to apply:** use anchors made of plain ASCII words; let the slice carry any special characters.

- Page count = form-feed chunks minus a trailing empty chunk (the verifier pops it). A naive
  split('\f') count is one too high.
- The Windows console prints pound signs, curly quotes, en dashes and bullets as a replacement glyph.
  The .txt files hold the real characters. Check with ascii(...) before assuming U+FFFD; never type
  a replacement glyph into an anchor.
- Shell edits (sed, heredoc + re.sub) mangle \u escapes in Python source. To change a line holding
  a special character, rewrite it by line index from Python, or use Edit.
- The verifier turns '-' and bullet glyphs into spaces, so a dash present in layout text but missing in plain still matches.
- Plain text scrambles tables: a row's opinion cell can sit far from its title, or row labels come after
  the cells (matrix). Read pairings from layout text; quote only the contiguous run in plain
  (e.g. title + opinion when adjacent, else the title alone) and add a note that pairing came from layout.
- Risk strategy: impact table, likelihood table, matrix figure, band table and escalation figure each
  sit on their own pages near the evaluation section; find them via the "Tables/Figures" contents page.
  Matrix rows are contiguous in plain as 5 labels then 5 scores; impact row labels are elsewhere.
- Committee report covers list appendices; check whether each appendix is actually in the PDF before
  expecting planned audits etc. Missing appendices become gaps sourced to the appendix list line.
- build_register.py reads corporate_register_threshold.score as the escalation-figure rule and bands
  as the table; band score_low null is treated as 0.
