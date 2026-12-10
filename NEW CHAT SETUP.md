# NEW CHAT SETUP - answers for the new designer chat on Moshe's Windows computer (Dec 10 2026, [CLAUDE-MAIN])

**Moshe's decision first (Dec 10, 18:19):** Moshe is redoing every design slowly, one at a time, with the new way (RULES.md L136),
in his main chat. The new chat has its own separate place and one job only: **Chassan cards** (his "Chusen Side" tcs-... cards).
Do not redo, post or change any other design or category. Moshe gives you one Chassan card at a time.

1. **Where I run:** in my own Linux cloud sandbox, not on Moshe's computer. /tmp/ts, /home/claude/fontpack, /home/claude/h5,
   /mnt/attach/outputs/nf3 and /mnt/user-data/uploads exist only in my sandbox. None of them is on Moshe's computer.
2. **The 75 fonts:** they were only in my sandbox. They are now in the repo under `fonts/google/` (free OFL / Apache Google fonts,
   37.8 MB, see fonts/google/README.md). Commit: see the commit that added this file.
3. **Paths:** done. `tools/remake/heb_fonts.json` now holds repo-relative paths (fonts/..., fonts/google/..., fonts/mz/...).
   New `tools/fontpaths.py` turns them into full paths on any computer. build.py, score.py, preflight.py, mkopts.py and
   tools/fontmatch/render.py all use it now (no /tmp/ts, /home/claude or /mnt paths left in tools/). Tested with my sandbox
   font folders hidden: build, score and preflight all ran.
4. **T21 / T22:** T21 is pushed (designs/T21, commit 66bf0f4). T22 is not pushed yet: its picture is still being made; it goes
   up when it passes its checks.
5. **Missing from the repo:** nothing you need. fonts/mz, assets/shtreimel, tools/examples, .claude/skills/design-checker and
   tools/examples/AGENT_PROMPTS.md are all there. Two helpers were only in my sandbox and are now in the repo:
   `tools/remake/side.py` (stack_block, the centred/side text block used by T21/T22 configs) and `tools/fontmatch/read_card.js`.
   My work folders (cfg.py, spec.json, raw pictures, gate files) stay in the sandbox; copy the shape of tools/examples instead.
   His study images are never in the repo (never commit his images).
6. **WHO code and IDs:** use **[CLAUDE-PC]** (added to WHO.md). Taken right now: every ID in designs/index.json, plus T22, B25,
   B26, B27 reserved by [CLAUDE-MAIN]. Moshe assigns your Chassan card IDs; never reuse an existing ID.
7. **His cards already taken for the remake:** see `REMAKE LIST.md` (new): tcs-025 -> T21, tbs-055 -> T22. Add your row first.
8. **Sample names already used on tenoyim designs (do not reuse, L131.3):**
   chassan: יוסף, שמעון, שמואל, אהרן, יעקב צבי, ישראל (T22, his words for now) / kallah: מרים, חנה, רבקה /
   fathers and families: כהן ושטערן, דוד שטערן, אברהם שטיין, יעקב ווייס, מרדכי לנדאו, גרינפעלד ושטיין, גרינוואלד ווייס,
   הורוויץ ולנדאו, משה כהן, יעקב שטרן, אהרן ליפשיץ, שלמה, משה ווייס, יצחק מאיר ברייער, זאב, אברהם יהושע העשל גוטמאן,
   (T22 for now: יואל אקערמאן, מאיר שמואל, נפתלי יחזקאל בראך, זעליג ווייס) / halls: ארמון, ארמון חן, בית שלמה, בית שמחה,
   שערי שמחה, (T22: פרדס יואל) / addresses: 1250 Ocean Ave, 1820 49th St, 4314 14th Avenue, 5300 13th Ave, 5308 13th Ave,
   (T22: 125 Heyward Street). To list them yourself: read the name/hall lines of designs/*/design.json.
   Note: tools/check_text.py requires the standard sample date for tenoyim: 'כ״ג כסלו תשפ״ז', 'ביום ה׳ פרשת וישב', English 'Dec'.
9. **Install:** Python 3.11+ (mine is 3.13), then
   `pip install pillow fonttools numpy opencv-python scipy playwright` and `python -m playwright install chromium`.
   The tools are written and tested on Linux. build.py now copies fonts in a way that works on Windows, but score.py and
   check_text-based scoring use /tmp and file:// paths that are not tested on Windows. Easiest: run them in WSL (Ubuntu) on the
   same clone; or fix those paths and test first.
10. **ChatGPT pictures:** plain chatgpt.com, the model the composer shows by default (in Moshe's ChatGPT today "GPT-6.2"),
    no special settings: paste the prompt, send, wait about 110 seconds. Pulling the picture without Download (L52) is written in
    `tools/picture/grab.py` (top of the file: canvas -> toDataURL JavaScript returning 'IMGDATA:...', then
    `python3 tools/picture/grab.py <saved tool result> raw.jpg`). Attaching a picture to ChatGPT: LOOP.md, last tip
    (rebuild the File with atob; fetch on a data URL is blocked by ChatGPT's CSP; paste with a ClipboardEvent + DataTransfer).
    Work only in your OWN ChatGPT tab; never type into or clear another chat's composer (L66).
11. **Reading his card:** now in `tools/fontmatch/read_card.js` (text layer + the font-sample canvas snippet), with
    tools/fontmatch/README.md for the matching steps.
12. **The three helpers:** in my chat I start them as helper agents (the Agent tool) inside this same chat session, each with
    the prompt from tools/examples/AGENT_PROMPTS.md, and they never make the design they judge. I do not know of a rule from
    Moshe against helpers on his account and cannot see one in the repo - ask Moshe before you start helpers, and follow
    what he says for your chat.
13. **Browser:** today my chat uses the built-in browser (the Claude app's own browser pane - Moshe's "Preferred browser"
    setting) for both his card and ChatGPT. L77f (Dec 5) is older. Use the browser your own session is set to, and your own
    ChatGPT tab.
14. **Posting:** `tools/remake/post.py spec.json` only writes into designs/ (and designs/index.json) on your clone. You then
    commit and push to main yourself (git pull --rebase first). GitHub Pages updates by itself in about a minute:
    https://moses699.github.io/tenoyim-studio/ (one design: add #ID, e.g. #T21).
15. **Pre-commit hook:** yes, run `git config core.hooksPath tools/hooks` in the new clone. It runs check_text.py and blocks a
    commit whose design fails it.
16. **Said by Moshe in the last day and not yet in RULES.md:** (a) he is redoing every design slowly, one at a time, the new way,
    and the new chat does Chassan cards only, in its own place (this file); (b) he will have the font creator make a calligraphy
    signature font - until then the closest is MZ Ktav 21 (tools/fontmatch/README.md); (c) he asked for a "Moshe's favorites"
    section on the studio page with a sub-section per category - on hold, not built yet. Everything else (level shtreimel L135,
    the his-layout method L136, keep his words on T22 for now) is in RULES.md.
