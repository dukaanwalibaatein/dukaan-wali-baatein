# Daily episode pipeline (runs unattended)

Slots: **11:00 IST** and **19:00 IST**, every day. Each run makes ONE episode for the next empty slot.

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

## 3. Script (Hinglish, single narrator, ~190–215 spoken words → 90–105 s)
Structure: hook question (0–3 s) → character A's mistake with 2–3 concrete, relatable details → numbers that hurt →
character B's smarter way (show it step by step, visual moments) → result with numbers → one-line dialogue →
book lesson: "Yahi baat <Author> ki kitaab <Title> kehti hai…" → END EXACTLY WITH:
"Comment kijiye… kya aapne bhi kabhi aisa kuch try kiya hai?"
ElevenLabs v4 tags at line starts: [curious] [sighs] [playful] [tired] [thoughtful] [excited] [warm].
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
   before it goes live; never publish without approval), providers youtube + instagram + facebook,
   media = final URL, videoThumbnailUrl = raw GitHub cover URL, youtubeData type "short", category EDUCATION,
   madeForKids false; instagramData type REEL, isAiGenerated true; facebookData type REEL only if the video is <= 89 s, otherwise type POST
   (Facebook Reels reject videos over 90 s).
   Caption: 2-line story hook, the lesson + book, "💬 Comment kijiye… kya aapne bhi kabhi aisa kuch try kiya hai?",
   "🔔 Aisi aur dukaan wali baatein ke liye follow karein.", 8 hashtags incl. #DukaanWaliBaatein #Shorts.
4. Update `IDEAS.md` (move idea to Done) and commit.
5. Notify the owner for APPROVAL: title, slot, final video URL, cover URL (raw GitHub), caption, Metricool planner link,
   and the instruction: "Approve: open Metricool → Planner → this draft → Schedule. If not approved, it will not post."
