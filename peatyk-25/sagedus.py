from collections import Counter
from pathlib import Path
from string import ascii_lowercase

tekst = Path(__file__).with_name("tekst.txt").read_text(encoding="utf-8").lower()
tahestik = set(ascii_lowercase + "õäöü")
sagedus = Counter(taht for taht in tekst if taht in tahestik)

for taht, arv in sagedus.most_common(10):
    print(f"{arv:3} {taht}")
