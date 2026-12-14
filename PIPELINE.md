# Daily episode pipeline (runs unattended)

Slot: **10:45 IST**, ONE video per day (owner, 3 Dec 2026). Each run makes ONE episode for today's 10:45 slot.


## Owner rules (always apply; added 30 Nov 2026)
1. **No background music.** `dwb.audio_bed` defaults to `music_gain=0.0`; never raise it.
2. **SFX at half volume.** `sfx_gain=0.5` is the default; keep it.
3. **No brand / app names anywhere in the video** (narration, captions, on-screen text, phone UIs): no WhatsApp, Instagram,
   Facebook, YouTube, Google, Paytm, PhonePe, Amazon, Swiggy, Zomato, etc. Use generic words: "phone pe message",
   "chat group", "society group", "video", "online", "UPI", "delivery app". Phone screens use invented, unbranded UIs.
   (Platform names are allowed only in the Metricool post settings and the #Shorts hashtag.)
4. **Every episode must look different.** Pick a new combination for `world2.room()` / `storefront_bg()`:
   `theme` (beige, mint, peach, sky, lilac, butter, rose, sage), `floor` (tiles, checker, planks, terrazzo, redoxide),
   `wood` (oak, walnut, light, teal, white, red), plus a new stock painter / back-wall items / foreground counter for the
   business. Do not reuse a theme or floor used in the previous 4 episodes; record the combo in the IDEAS.md "Set look" column.
5. **Character quality check.** Before the full render, render a QA sheet of every character + gesture used in the
   episode (char2.render at scale 0.5) and look for: hands cut off at the canvas edge, forearms crossing the face,
   arms bending backwards, props floating away from the hand, tags/cards over faces, characters cut by the frame edge
   in close-ups. Fix the gesture target or framing before rendering.
6. **Hair + hands (fixed 1 Dec):** char2 now draws hair in two layers (hair_behind for volume/long hair/bun/ponytail +
   hair_front with parting, strands and highlight). New style "long" for open hair. Gesture changes blend over 0.35 s
   (no snapping hands); hand positions quantised to 2 px. Keep using these; never go back to flat cap-hair.
7. **No dead air:** every shot must have something moving or appearing in its first second (an insert, label or
   character action). Never show an empty background while the narrator introduces the next idea.
8. **Character sheet first (owner request 1 Dec).** Before any rendering run
   `python3 engine/charsheet.py episodes/epNN/charsheet.jpg <all characters> <all gestures used> <all moods used>`,
   open the image and check every cell: hair (front + back view), hands (red border = hand cut off at the canvas edge),
   props in hand, arms not crossing the face, elbows natural. Fix char2.py and re-run until clean. Commit the sheet.
9. **Check the final video twice, then ask for approval.** After the full render run
   `python3 engine/videoqa.py episodes/epNN/render2/video_bed.mp4 episodes/epNN/qa1 <CUTS comma-separated>`:
   pass 1 = look at EVERY frame in the qa1/sheet_*.jpg contact sheets (1 frame per second); pass 2 = qa.json
   (frozen picture > 1.5 s, sudden jumps inside a shot, duration, size, audio). Fix every issue, re-render, and run it
   again into qa2/. Only when qa2 is clean (no issues, every contact-sheet frame looked at) create the Metricool draft and
   send the approval request. Mention in the approval message that both QA passes were clean.
10. **Every shot moves.** No shot may have z0 == z1 and x0 == x1 and y0 == y1 in SHOTS; book cards sway (built in).
11. **Cover has no episode number.** Since Ep10 the owner-approved cover is the SCENE COVER, version A
    (`python3 thumbnail/scene_cover.py episodes/epNN/cover.json media/epNN/cover.jpg`): the episode's own set as the
    background + main character(s) big, Bricolage headline on a Patta/Chandan panel at the top, dark stat box bottom-left,
    "Kitaab:" pill. cover.json needs "scene" and "chars" (keep heads below the headline panel, ~waist 2000-2250 at scale 1.55).

## 0. Setup
```
git clone https://github.com/dukaanwalibaatein/dukaan-wali-baatein && cd dukaan-wali-baatein
pip install --break-system-packages cairosvg pillow numpy fonttools
mkdir -p ~/.fonts && cp engine/fonts/*.ttf ~/.fonts/ && fc-cache -f
```
ffmpeg must exist (`which ffmpeg`).

## 1. Guards (stop early, notify the owner)
- Creative Claw `get_credits_balance` < 60: stop, send a push notification: "Credits low (N). Top up Creative Claw to continue daily videos."
- Metricool `getScheduledPosts` (brand 8435500, Asia/Calcutta): if the target slot already has a post, stop quietly.

## 2. Pick the idea
First unused item in `IDEAS.md` → "Next up". New business, new character names, new book every time.

## 3. Script (Hinglish, single narrator)
**Since Ep10 (owner plan, 3 Dec): 50–76 s**, ₹ loss line on screen from frame 1, 3 numbered rules as on-screen cards,
end with "Aap X ho ya Y? Comment mein likho… kal milte hain, ek nayi dukaan ke saath." Facebook type REEL (< 90 s).
Older notes below (90–105 s) are superseded on length.
Structure: hook question (0–3 s) → character A's mistake with 2–3 concrete, relatable details → numbers that hurt →
character B's smarter way (show it step by step, visual moments) → result with numbers → one-line dialogue →
book lesson: "Yahi baat <Author> ki kitaab <Title> kehti hai…" → END EXACTLY WITH:
"Comment kijiye… kya aapne bhi kabhi aisa kuch try kiya hai?"
No brand/app names in the script (see Owner rules). ElevenLabs v4 tags at line starts: [curious] [sighs] [playful] [tired] [thoughtful] [excited] [warm].
Write numbers in words in the spoken text (pandrah hazaar), digits in captions (₹15,000). AVOID numbers that sound
like other words: 60 'saath' is heard as 7 'saat' or 'with'. Write 'sixty', or rephrase. Same care with 70 'sattar' vs 17 'satrah'.
After transcribe, compare the transcript with the script: if a number or name was misheard, fix the script and regenerate. Book titles in words
(Hundred Million Dollar Offers). Save to `episodes/epNN/script.txt`.

## 4. Narration (Creative Claw: audio ONLY)
`generate_speech` model `speech/elevenlabs-v4`, voice_id `dVTC43Yewy5fAIcmsISI` (Anvi), extras `{"language_code":"hi"}`.
Then `transcribe` (audio_url, language_code "hi") → read duration + sentence timings. For phrase starts, WebFetch the
"Word timestamps JSON" URL asking for start times of the first word of each caption phrase and end times of sentence ends.
(The sandbox cannot download from cdn.creativeclaw.co; the narration audio never enters the sandbox.)

## 5. Animation (our own code: NO Creative Claw images/video). STYLE v2 (approved by owner)
Look = **DukaanDidi-style characters + Chaipter-style backgrounds/camera in DukaanDidi colours.**
Template: `episodes/ep02/story2.py` (copy to `episodes/epNN/story2.py`; it imports inserts from story.py: copy what you need).
- Characters: `engine/char2.py`. Waist-up, big heads, lidded almond eyes, detailed clothes. Add new people to `PEOPLE`
  (skin, hair: bun/pony/spiky/side/short/bald, hcol, top, trim, kind: saree/kurta/kurti/shirt/sweater, extras: beard,
  mustache, bindi, earrings, necklace, glasses, vest, apron, strap, body). Behaviour via `C.act(name, t, gesture, mood,
  talking)`; gestures: rest counter explain point phone think shrug wave cross hold show cheer facepalm type write;
  moods: neutral happy bored tired sad shock smug angry worried. Props: phone camera pen cup plate file money.
  `back=True` renders the back view for over-the-shoulder shots.
- Sets: `engine/world2.py`: `room()` one-point-perspective shop interior with converging stocked shelves (stock
  "frames"/"boxes"; add new stock painters for new businesses), `room_with_board()`, `storefront_bg()` + `facade_frame()`
  exterior with neighbours, `venue()`, `plain()`, `counter_fg()`. Palette `PAL` (soft beige, lavender, teal, terracotta, mustard).
- Shot grammar (vary every 4–8 s): establishing storefront → over-the-shoulder (customer back in foreground, keeper
  behind counter) → close-ups with blurred background → infographic cards on `plain()` → reaction close-ups.
  Every shot has a camera move: SHOTS entries (start, fn, z0, z1, x0, x1, y0, y1) = slow push-in/pull-out + pan,
  plus handheld micro-sway; snap-zoom on cuts and punch-ins on key words.
- Talking characters get lip movement from TALK windows; everyone breathes, blinks and sways.
- QA: `python3 story2.py <t1> <t2> ...` renders stills to `render2/prev_*.jpg`; check one still per shot for overlaps,
  cut-off text, tags covering faces. Then the full render: `python3 story2.py` → `render2/video_bed.mp4`.

## 6. Cover
`thumbnail/thumbnail.py`: episode N colours switch every 3 episodes (Patta green / Chandan cream), Bricolage font.
Save to `media/epNN/cover.jpg`.

## 7. Publish
1. Copy `render2/video_bed.mp4` → `media/epNN/video_bed.mp4`; commit + push (main).
2. Creative Claw `add_audio_to_video`: video_url = raw.githubusercontent.com/.../media/epNN/video_bed.mp4,
   audio_url = narration URL, audio_mode "mix", original_volume 1, added_volume 1. check_job → final URL.
3. Metricool `createScheduledPost` (blogId 8435500) at the slot **with `"draft": true`** (the OWNER APPROVES every video + cover
   before it goes live; never publish without approval) **and `"autoPublish": false`** (owner, 13 Dec: Metricool's automatic
   publishing hits "You have reached your Metricool account limit", so posts go out in MANUAL mode: at the slot time the
   Metricool phone app notifies the owner, who taps it to publish), providers youtube + instagram + facebook,
   media = final URL, videoThumbnailUrl = raw GitHub cover URL, youtubeData type "short", category EDUCATION,
   madeForKids false; instagramData type REEL, isAiGenerated true; facebookData type REEL only if the video is <= 89 s, otherwise type POST
   (Facebook Reels reject videos over 90 s).
   Caption: 2-line story hook, the lesson + book, "💬 Comment kijiye… kya aapne bhi kabhi aisa kuch try kiya hai?",
   "🔔 Aisi aur dukaan wali baatein ke liye follow karein.", 8 hashtags incl. #DukaanWaliBaatein #Shorts.
4. Update `IDEAS.md` (move idea to Done) and commit.
5. Notify the owner for APPROVAL: title, slot, final video URL, cover URL (raw GitHub), caption, Metricool planner link,
   and the instruction: "Approve: open Metricool → Planner → this draft → Schedule. If not approved, it will not post."

## 9a. ENDING RULE (owner, 14 Dec — overrides the keyword ending below)
Every video ends with: moral "X se nahi, Y se" → ONE open question to the viewer → "Comment mein likhiye!" and STOP.
NO comment keyword any more (no DIKHAO/HISAAB). Spoken: "...? Comment mein likhiye!"
On screen (last ~4 s), three stacked lines in the bold rounded font, white fill + thick black outline, cream grid bg:
  line 1-2 = the question, with ONE key word in yellow (#FFC83D) caps, e.g. "Aapke customer asal / mein kaun sa KAAM / poora karwana chahte hain?"
  line 3 = "COMMENT" in yellow + " mein likhiye!" in white.
Captions follow the same: question + "Comment mein likhiye 💬" (no keyword).

## 9. Ending, caption and comment rules (pinned comment: see section 11, A/B question) (owner request 5 Dec, from studying talkwithnirali + dukaandidi)
**Video ending (last ~6 s):** one-line moral in a "X se nahi, Y se" shape (e.g. "Log madad se nahi, naam se darte hain"),
then ONE direct question about the viewer's own business, and STOP. No "kal milte hain" sign-off after the question
(it adds dead seconds and kills the replay loop). Put the comment keyword on screen in the last 3 s: `Comment: "NAAM"`.
Script line template: "Kyunki… <moral>. Aapki dukaan mein <specific question>? Comment mein '<KEYWORD>' likho."
**Caption structure (all 3 platforms):**
1. Hook line = the problem as a question + one emoji ("Sasta becha… phir bhi galla khaali? 😶")
2. 2–3 short lines of story that DO NOT reveal the answer (curiosity gap: "Asli wajah daam nahi thi… reel mein dekho")
3. `Aaj hi karo 👇` + 3–5 checklist lines with ☐
4. `📌 Save karo, is hafte tick karna`
5. Question about THEIR business + `Comment mein "KEYWORD" likho 💬`
6. `Kisi <specific profession> dost ko bhej do 😊` (name the exact profession, not "dost")
7. 5 hashtags: #DukaanWaliBaatein #SmallBusinessIndia #<niche> #BusinessTips #BusinessGrowth
8. Keyword line in square brackets for search: [golgappa business, price war, customer psychology, sales strategy]
**Keyword-for-guide** ("Comment BAKE, main guide bhejti hoon") gets the most comments (dukaandidi: 380 vs ~5), but only
use it when the owner will actually send the guide in DMs. Otherwise use the keyword + question version.
**YouTube base tags (8, always first):** dukaan wali baatein, business tips in hindi, small business ideas hindi,
dukaan kaise chalaye, dukaan me grahak kaise badhaye, business kahani hindi, book summary in hindi, hinglish business.
**Times (IST):** Instagram + Facebook 11:00; YouTube Shorts 16:00 (Metricool peak every day). Weekends ~half reach.

## 10. Story shape (owner request 5 Dec): ONE hero, emotion, no rivals
No "X vs Y" / two-competitor stories any more. Tell ONE main character's journey:
loss line (₹) → a human moment that hurts (a specific person let down: a child, an old customer, a bride) →
a quiet night / turning point → 3 rules → the SAME person comes back and this time it works (payoff mirrors the loss) →
number result → book line → moral "X se nahi, Y se" → question + comment keyword. Pinned comment: a personal question
("Aapka sabse mushkil 'na' kaunsa tha?"), not "aap X ho ya Y".
**Update (owner, 5 Dec):** the fix is NOT always "3 niyam" read out as a numbered list. Use 2, 3 or 4 changes
(vary it episode to episode) and SHOW them through what the hero does (a night routine, what the customer notices,
a before/after day, a note on the wall), not "1… 2… 3…" every time. On-screen cards can still number them.
**Script style (owner, 5 Dec):** amounts and counts as digits (₹80,000, 50 dawaiyan, 3 din), the fix gets a DIFFERENT intro line every
episode (never reuse "Phir X ne naya tareeka nikala" back to back; e.g. "Agli subah Mohan ne apni parchi-book badal di.",
"Us din se Deepak ki dukaan ke 3 usool ban gaye.", "Pari ki woh khaamoshi Mohan ko 3 baatein sikha gayi."), and each step starts with an ordinal WORD: "Pehla… Doosra… Teesra… (Chautha…)".

## 11. Characters and animation quality (owner request 8 Dec: "don't repeat the same character twice, don't make a character look like any previous video, resolve all character design and animation issues")
**Characters: every person on screen is a brand-new design, every episode — heroes, customers, friends, crowd extras.**
- Never reuse a `char2.PEOPLE` entry from an earlier episode, not even in the background. Add new entries named `eNN_<name>` (e.g. `e15_harish`, `e15_aarav`), and never reuse a first name from the Done table in IDEAS.md.
- New designs must not look like anyone before. Change several of: hair style, hair colour, outfit kind, top colour family, skin tone, body size, accessories (beard / mustache / glasses / bindi / earrings / apron / vest / shawl / coat / turban). Age, job and region should show in the design: an old man is grey and maybe glasses + shawl, a hill vendor a sweater + muffler, a mechanic a stained shirt, a school kid smaller with a uniform.
- If char2 has no free combination left, ADD a new variant to char2 (a new hair style such as curly/braid/cap, a new outfit kind such as jacket/hoodie/uniform/dupatta) instead of repeating an old look.
- Mandatory gate before any preview render: `python3 engine/charcheck.py episodes/epNN/story2.py NN` must print OK. It fails on any reused key and on any look-alike (similarity score ≥ 3.0; hair families count 1.5, a plain mustache on both 0.75). Then make the character sheet and look at it next to the last 3 episodes' charsheet.jpg.

- Owner instruction (10 Dec): do not use Muslim names or Muslim-identifying looks (e.g. skullcap, hijab, burqa) for any character, hero or extra.

**Animation issues to fix and check for in every preview still (from Ep14 review):**
1. Props must match the story (Ep14 showed a plate of samosas for noodles). If the right prop does not exist in char2, draw it in the scene instead of using a wrong one, or use no prop.
2. Nothing passes through a body or covers a face: umbrella poles, cart parts, signs, bubbles, cards, hearts, stat boxes. Speech/thought bubbles sit ABOVE heads and replace each other instead of stacking down over faces.
3. At most 5 people in a frame, no two faces overlapping; crowds are 2 rows with a clear gap, back row smaller.
4. Every visible person changes gesture or expression at least every 3 s (react to what is said: shock on the loss line, smile on the payoff, look at whoever is talking); only the speaker's mouth moves.
5. Use the right body for the shot: walk people in and out with `D.walker` when someone arrives or leaves; sitting people actually sit; close-ups crop at the chest, not mid-face.
6. Characters stand on the ground of the set (feet/waist line consistent with the floor perspective) and are sized for the distance: near people bigger, far people smaller, never floating.
7. Different shots of the same place keep the same props in the same positions (continuity).
8. QA: check one still per shot AND the qa1/qa2 contact sheets specifically for items 1–7; fix and re-render the affected segment before publishing.

**Pinned (first) comment:** an easy either/or question the viewer can answer with one letter, tied to the story, e.g.
"Aap kahan khaoge? 🍜\n🅰️ ₹180 wala cafe, fairy lights ke saath\n🅱️ ₹40 wali Sunset seat, apne naam ki plate ke saath\nComment mein A ya B likho 👇". Do not repeat the caption's keyword ask in the pinned comment.
