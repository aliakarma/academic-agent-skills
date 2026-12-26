# Hidden characters

Invisible Unicode, bidirectional controls, tag characters, exotic spaces, and look-alike letters often arrive through
copy and paste. They break search, copying, diffs, LaTeX builds, and screen readers.

`clean_text.py` removes or normalizes known ones and reports exact counts. By default it keeps the characters that emoji,
joining scripts, Mongolian, Khmer, Hangul, Arabic, and Syriac text need. The workflow also leaves spaces alone by default,
so multilingual typography stays intact. The aggressive flags can damage intentional text and stay opt-in.
