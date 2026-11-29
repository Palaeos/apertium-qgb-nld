"""After generation: every sentence starts with a capital.

German/Dutch sentence starts are often lost in transfer: the article is dropped
(Der Mann hat ... -> ixu le oko ...) or the reorder puts another word first. Same rule as
apertium-qgb-eng/eng-qgb-postformat.py (without its English "I" -> mi step).

A hyphen left glued to the end of a word is dropped: Zaubertrank-Wettbewerb becomes the
Globasa compound iksirkonkurexey, and the hyphen (a blank between the two units) ends up
after it ("iksirkonkurexey- lefe"). A dash used as punctuation has spaces on both sides.
The same file lives in apertium-qgb-deu and apertium-qgb-nld; keep the two copies identical."""
import re
import sys

# start of a line, or after . ! ? (plus closing quotes), then blanks/superblanks and opening
# quotes/brackets, then the first letter
START = re.compile(r'((?:^|(?<![.…])[.!?](?![.…])["”»)]?)(?:\s|\[[^\]]*\])*["“«(„]?)([^\W\d_])', re.M)


TRAILING_HYPHEN = re.compile(r"(?<=[^\W\d_])-(?=\s)")


def main():
    text = TRAILING_HYPHEN.sub("", sys.stdin.read())
    sys.stdout.write(START.sub(lambda m: m[1] + m[2].upper(), text))
    sys.stdout.flush()


main()
