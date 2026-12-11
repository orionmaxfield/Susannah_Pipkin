# Release order for Friday, December 11, 2026 (and the Episode 5 follow-up on Friday, December 18)

Repo `orionmaxfield/Susannah_Pipkin`. Live site = `main`, served by Cloudflare Pages (project `susannah-pipkin`; every branch gets a preview at `https://<branch-with-slashes-as-dashes>.susannah-pipkin.pages.dev`). Anything merged to `main` and pushed is live within a minute or two. **No merge or push to `main` without Orion's "publish".** Episode 4 goes public on YouTube Fri Dec 11, 2026 at 5:00 PM MT; its site page must not lose `noindex` before then.

Branches, in merge order:

| # | Branch | What it is | Noindex? |
|---|--------|------------|----------|
| 1 | `claude/ep4-page-dec9` (8a362ee) | Episode 4 page, cards, sitemap; video id and runtime already filled | yes, on the Ep 4 page: remove in step 1 |
| 2 | `claude/apple-link-dec10` (e897281) | Apple Podcasts links in `config.js`, Ep 1 Apple episode link, hidden Amazon buttons, RSS alternate | none |
| 3 | `claude/ep5-page-dec10` (this branch) | Episode 5 page, `/episodes/` Coming up section + ItemList JSON-LD, sitemap, this doc | yes, on the Ep 5 page: remove Dec 18 (step 3c), NOT Dec 11 |
| 4 | `claude/seo-rebase-dec9` (e4dcaea) | `llms.txt`, FAQ JSON-LD on home, logo alt text, shorter home description | none |

All four were test-merged in this order on Dec 10 (throwaway branch, deleted): the only conflict is `README.md` between 2 and 4, resolved in step 4. `check_site.py` is clean on the combined tree apart from the intended Episode 5 placeholders.

Every step below runs in a clean checkout of the repo (`cd ~/agents/repos/Susannah_Pipkin`), after `git fetch origin`. The checker is `python3 -I ~/agents/state/lds-sex/scripts/check_site.py .` (prints `PROBLEM:` lines on failure; "placeholders still to fill" lines for Episode 5 are expected until Dec 18).

---

## Step 1 (Fri Dec 11, after 5:00 PM MT and Orion's "publish"): Episode 4 page

1a. Remove the noindex on the Ep 4 branch. The page has one `<meta name="robots" content="noindex">` line and a 3-line draft comment at the top; both go:

```
git checkout claude/ep4-page-dec9
sed -i '' '/<meta name="robots" content="noindex"> <!-- remove on release -->/d; /<!-- EPISODE 4, UNRELEASED DRAFT/,/final cut\. -->$/d' episodes/04-painful-sex-and-vaginismus-pelvic-floor-tension.html
grep -c "noindex\|UNRELEASED" episodes/04-painful-sex-and-vaginismus-pelvic-floor-tension.html   # must print 0
python3 -I ~/agents/state/lds-sex/scripts/check_site.py .                                           # no PROBLEM lines, no placeholders
git commit -am "Episode 4: remove noindex for release" --trailer 'Co-Authored-By: Claude Fable 5.1 <noreply@anthropic.com>'
```
(The video id D29bheXroq0 and runtime 33:36 were filled on Dec 10 in commit 8a362ee; confirm the id matches YouTube Studio before this step.)

1b. Merge and push (this makes the Ep 4 page, cards and home "latest episode" live):

```
git checkout main && git pull --ff-only origin main
git merge --ff-only claude/ep4-page-dec9
git push origin main
```
If `--ff-only` fails because `main` moved: `git rebase main claude/ep4-page-dec9`, re-run the checker, then merge again.

1c. Confirm https://latterdaysex.net/episodes/04-painful-sex-and-vaginismus-pelvic-floor-tension.html loads with the embed playing (public after 5:00 PM), and that `curl -s https://latterdaysex.net/episodes/04-painful-sex-and-vaginismus-pelvic-floor-tension.html | grep -c noindex` prints 0.

## Step 2 (Dec 11, right after step 1): Apple Podcasts links

No noindex on this branch. It is user-facing (Apple buttons go from "soon" to working), so it still needs Orion's publish OK.

```
git checkout main
git merge --no-ff claude/apple-link-dec10 -m "Merge claude/apple-link-dec10: Apple Podcasts links, hidden Amazon buttons, RSS alternate" --trailer 'Co-Authored-By: Claude Fable 5.1 <noreply@anthropic.com>'
python3 -I ~/agents/state/lds-sex/scripts/check_site.py .
git push origin main
```
Follow-up (not blocking): the Ep 4 listen rows predate the hidden Amazon button. Copy the `<a class="listen-btn" data-link="amazon" hidden>` line from any Ep 3 card into the Ep 4 page and the four Ep 4 cards (`episodes/index.html`, `index.html`, `topics/shame-and-faith.html`, `topics/newlyweds-and-first-years.html`). The same applies to the Ep 5 page and card after step 3.

## Step 3 (Dec 11, after step 2): Episode 5 page, unreleased

3a. Merge with the noindex LEFT IN PLACE. Nothing on this branch is wrong to have live before Dec 18: the Ep 5 page carries `<meta name="robots" content="noindex">`, shows a "comes out Friday, December 18" callout where the player will be, and `/episodes/` lists it under "Coming up" with Episode 6. The YouTube id and runtime do not exist yet (the video is not uploaded), so the placeholders `YOUTUBE_ID`, `RUNTIME_MIN` and `PT_MM_M_SS_S` stay in the page's JSON-LD and in two HTML comments until 3c.

```
git checkout claude/ep5-page-dec10
git rebase main                      # main now has steps 1 and 2; no conflicts expected (tested Dec 10)
python3 -I ~/agents/state/lds-sex/scripts/check_site.py .   # no PROBLEM lines; 10 Episode 5 placeholders listed (expected)
git checkout main
git merge --ff-only claude/ep5-page-dec10
git push origin main
```
Then confirm `curl -s https://latterdaysex.net/episodes/05-low-sexual-desire-in-women-youre-not-broken.html | grep -c noindex` prints 1 (still hidden from search) and https://latterdaysex.net/episodes/ shows "Coming up" with Episodes 05 and 06.

If Orion would rather not have the Ep 5 page live early at all, skip 3a on Dec 11 and do steps 3a-3d together on Dec 18; the order with step 4 does not matter (tested both ways).

3b. Before Thu Dec 17 6:00 PM MT: upload Ep 5 to YouTube as scheduled for Fri Dec 18 5:00 PM MT (ep5-release-kit.md section 6, steps 1-5) and read the video id and the length (MM:SS) off the Studio Details page.

3c. **Fri Dec 18, after 5:00 PM MT and Orion's "publish": the Episode 5 noindex removal.** One script does the whole release edit on the branch. It fills every placeholder, deletes the noindex meta and the draft comment, swaps the coming-soon callout for the YouTube embed + listen row, moves the Episode 5 card to the top of `/episodes/`, drops its Coming up entry, shows the Episode 7 Coming up entry and adds Episode 5 to the ItemList JSON-LD. It refuses to run twice.

```
git checkout claude/ep5-page-dec10 && git rebase main
python3 -I docs/release-ep5.py <VIDEO_ID> <MM> <SS>       # e.g. python3 -I docs/release-ep5.py D29bheXroq0 33 36
grep -c "noindex\|UNRELEASED\|EP5-\|YOUTUBE_ID\|RUNTIME_MIN\|PT_MM_M_SS_S" episodes/05-low-sexual-desire-in-women-youre-not-broken.html episodes/index.html   # both 0
python3 -I ~/agents/state/lds-sex/scripts/check_site.py .   # no PROBLEM lines, no placeholders
```
Hand edits in the same commit (the kit, section 4, "Also update"):
- `index.html`: hero button `href="episodes/04-..."` → `episodes/05-low-sexual-desire-in-women-youre-not-broken.html`; replace the "Latest episode" card with the released Episode 5 card from `episodes/index.html` (drop the `../` on every href/src). Pattern: `git show 173ab97 -- index.html`.
- `topics/desire-differences.html` and `topics/shame-and-faith.html`: add the same card at the top of the episode list. Pattern: `git show 173ab97 -- topics/shame-and-faith.html`.
- If the hosts want the infertility segment out of the public copy: delete takeaway 3, the fourth Memorable moment and discussion question 3 on the Ep 5 page (marked in an HTML comment there).
- `llms.txt` (exists once step 4 is in): add the Episode 5 line from the list at the end of this doc.
- Hidden Amazon button in the Ep 5 listen rows (see step 2 follow-up), if the apple branch is in.

```
python3 -I ~/agents/state/lds-sex/scripts/check_site.py .
git commit -am "Episode 5: release (video id, runtime, remove noindex, promote card, home and topic cards)" --trailer 'Co-Authored-By: Claude Fable 5.1 <noreply@anthropic.com>'
git checkout main && git merge --ff-only claude/ep5-page-dec10 && git push origin main
```

3d. Confirm https://latterdaysex.net/episodes/05-low-sexual-desire-in-women-youre-not-broken.html plays the video and has no `noindex`, `/episodes/` shows Episode 05 at the top and "Coming up" with Episodes 06 and 07, and the home "Latest episode" card is Episode 5.

## Step 4 (Dec 11, after step 3; safe at any time): SEO / AI-search rebase

No noindex. The one conflict is `README.md` (the apple branch rewrote "Adding an episode" step 6; this branch adds a sentence to step 5). Keep both:

```
git checkout main
git merge --no-ff claude/seo-rebase-dec9 -m "Merge claude/seo-rebase-dec9: llms.txt, FAQ schema, logo alt text" --trailer 'Co-Authored-By: Claude Fable 5.1 <noreply@anthropic.com>'
# on the README.md conflict:
git checkout claude/apple-link-dec10 -- README.md
sed -i '' 's|^5. Add the new URL to `sitemap.xml`.$|5. Add the new URL to `sitemap.xml`. Add one line for the episode to `llms.txt` (the plain-text summary AI search tools read).|' README.md
sed -i '' 's/| `sitemap.xml`, `robots.txt`, `site.webmanifest` | SEO \/ PWA basics |/| `sitemap.xml`, `robots.txt`, `llms.txt`, `site.webmanifest` | SEO \/ AI-search \/ PWA basics |/' README.md
git add README.md && git commit --no-edit
```
Then add the Episode 4 line to `llms.txt` (below), run the checker (it also checks `llms.txt` links), commit on `main`, push.

```
python3 -I ~/agents/state/lds-sex/scripts/check_site.py .
git commit -am "llms.txt: add Episode 4" --trailer 'Co-Authored-By: Claude Fable 5.1 <noreply@anthropic.com>'
git push origin main
```

## llms.txt lines (under "## Episodes", above the "All episodes" line)

Episode 4, on Dec 11 once step 4 is in:
```
- [Episode 4: Painful Sex and Vaginismus: Understanding Pelvic Floor Tension](https://latterdaysex.net/episodes/04-painful-sex-and-vaginismus-pelvic-floor-tension.html): Published Dec 11, 2026. What vaginismus is, why the pelvic floor braces, what husbands can do to take the pressure off, and the first steps couples can take together.
```
Episode 5, on Dec 18 in step 3c (not before: the line says Published):
```
- [Episode 5: Low Sexual Desire in Women: You're Not Broken](https://latterdaysex.net/episodes/05-low-sexual-desire-in-women-youre-not-broken.html): Published Dec 18, 2026. Why a wife with low desire is not "broken": the diagnosis only women get, infertility and sex-as-a-goal, decision fatigue, the mental load, and why being able to count on a husband brings desire back.
```
Also change the "New episodes come out weekly on YouTube and Spotify" sentence at the top of `llms.txt` to "YouTube, Spotify and Apple Podcasts" once the apple branch is in.

## Rollback

Each step is one or two commits on `main`. `git revert <merge-sha> -m 1` for a merge commit, or `git revert <sha>` for a plain commit, then push; Cloudflare Pages redeploys. Or roll back to the previous deployment in the Cloudflare Pages dashboard.

## What the Episode 5 kit (ep5-release-kit.md) did not have on Dec 10

- YouTube video id (not uploaded), episode length, and so runtime and `PT..M..S` duration: placeholders.
- Chapters: placeholders in the kit; the page does not carry chapters (same as Ep 1-4).
- Spotify and Apple episode links: Spotify button = show link, Apple = `#` (filled by `config.js` once the apple branch is in).
- Any confirmation that the quotes and takeaways are in the final cut (all [BRIEF, not heard]).
- Episode 6 and 7 titles, dates and summaries are working titles from the production briefs (clip-plan-dec10-20.md section 6); Ep 6's file is not marked Final and a Dec 25 release is not confirmed; Ep 7 has no final file.
