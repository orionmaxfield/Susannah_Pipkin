# Episode 5 release-day edit (docs/RELEASE-ORDER.md step 3c). Run from the repo root on branch claude/ep5-page-dec10:
#   python3 -I docs/release-ep5.py VIDEO_ID MM SS      (MM:SS = the length shown on the YouTube Studio Details page)
# Fills every placeholder, removes the noindex meta and the draft comment, swaps the coming-soon callout for the
# YouTube embed + listen row, promotes the Episode 5 card on /episodes/, drops its Coming up entry, shows the
# Episode 7 Coming up entry and adds Episode 5 to the ItemList JSON-LD. Safe to run once; it refuses a second run.
import re, sys, pathlib
vid, mm, ss = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
assert re.fullmatch(r"[A-Za-z0-9_-]{11}", vid), "YouTube ids are 11 characters"
minutes = mm + (1 if ss >= 30 else 0)
page = pathlib.Path("episodes/05-low-sexual-desire-in-women-youre-not-broken.html")
idx = pathlib.Path("episodes/index.html")
assert page.exists() and idx.exists(), "run this from the repo root"
assert "EP5-PLAYER-RELEASE" in page.read_text() and "EP5-RELEASE-CARD" in idx.read_text(), "Episode 5 has already been released on this branch; nothing to do"
for f in (page, idx):
    t = f.read_text()
    t = t.replace("YOUTUBE_ID", vid).replace("RUNTIME_MIN", str(minutes)).replace("PT_MM_M_SS_S", f"PT{mm}M{ss}S")
    f.write_text(t)
t = page.read_text()
t = re.sub(r"<!-- EPISODE 5, UNRELEASED DRAFT.*?-->\n", "", t, count=1, flags=re.S)
t = t.replace('  <meta name="robots" content="noindex"> <!-- remove on release -->\n', "", 1)
# player: drop the coming-soon callout, uncomment the embed + listen row
t = re.sub(r"        <!-- EP5-PLAYER-START:.*?<!-- EP5-PLAYER-END -->\n", "", t, count=1, flags=re.S)
t = t.replace("        <!-- EP5-PLAYER-RELEASE\n", "", 1).replace("        EP5-PLAYER-RELEASE-END -->\n", "", 1)
t = re.sub(r'<span class="eyebrow">Episode 05 · Coming Fri Dec 18, 2026 · 5:00 PM MT</span> <!-- EP5-EYEBROW:[^\n]*-->',
           f'<span class="eyebrow">Episode 05 · Dec 18, 2026 · {minutes} min</span>', t, count=1)
for bad in ("noindex", "UNRELEASED", "EP5-", "RUNTIME_MIN", "YOUTUBE_ID", "PT_MM_M_SS_S", "Coming Fri"):
    assert bad not in t, bad
page.write_text(t)
t = idx.read_text()
t = re.sub(r"        <!-- EP5-RELEASE-CARD:.*?removed so the card appears at the top of the list, and the Episode 5 entry under Coming up is deleted\.\n", "", t, count=1, flags=re.S)
t = t.replace("        EP5-RELEASE-CARD-END -->\n", "", 1)
t = re.sub(r"        <!-- EP5-COMING-START:.*?<!-- EP5-COMING-END -->\n", "", t, count=1, flags=re.S)
t = re.sub(r"        <!-- EP7-COMING-START:[^\n]*\n", "", t, count=1)
t = t.replace("        EP7-COMING-END -->\n", "", 1)
item5 = ('      {"@type": "ListItem", "position": 5, "item": {"@type": ["PodcastEpisode", "Episode"], "name": "Low Sexual Desire in Women: You\'re Not Broken", '
         '"episodeNumber": 5, "datePublished": "2026-12-18", "url": "https://latterdaysex.net/episodes/05-low-sexual-desire-in-women-youre-not-broken.html", '
         '"partOfSeries": {"@type": "PodcastSeries", "name": "Latter-Day Sex", "url": "https://latterdaysex.net/"}}}')
assert '"numberOfItems": 4,' in t
t = t.replace('"numberOfItems": 4,', '"numberOfItems": 5,', 1)
t = t.replace('}}}\n    ]\n', '}}},\n' + item5 + '\n    ]\n', 1)
for bad in ("EP5-", "EP7-", "YOUTUBE_ID", "RUNTIME_MIN", "PT_MM_M_SS_S"):
    assert bad not in t, bad
idx.write_text(t)
print(f"Episode 5 released on the site: id {vid}, {mm}:{ss:02d} -> {minutes} min, PT{mm}M{ss}S. Now run check_site.py and the Coming up section should list Episode 6 and Episode 7.")
