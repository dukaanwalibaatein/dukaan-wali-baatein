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

## 5. Animation (our own code: NO Creative Claw images/video)
Copy `episodes/ep02/story.py` as the template → `episodes/epNN/story.py`:
- `P` caption phrases with real timings, `TALK` windows for quoted lines, `CUTS` (new scene every 4–8 s), `PUNCH` key words.
- New sets in `engine/world.py` when the business needs them (full backgrounds: sky, buildings, interior details).
  Reuse `street()`, `studio()`, `wedding()`, `plain_bg()` patterns; add a new interior function per business.
- New cast in `engine/rig.py` CHARS (skin, shirt, pants, hair fn, extras: beard, bindi, strap, jacket, dupatta, glasses).
- Every scene needs motion: idle sway, talking mouths, walkers (side view), pop-in cards, stamps, icons, punch-ins.
- QA: `python3 story.py <t1> <t2> ...` renders stills to `render/prev_*.jpg`; check 15–20 stills (every scene)
  for overlaps, cut-off text, clipped limbs, unreadable cards. Fix, then full render:
  `python3 story.py` → `render/video_bed.mp4` (music + SFX ducked under speech, no narration).

## 6. Cover
`thumbnail/thumbnail.py`: episode N colours switch every 3 episodes (Patta green / Chandan cream), Bricolage font.
Save to `media/epNN/cover.jpg`.

## 7. Publish
1. Copy `render/video_bed.mp4` → `media/epNN/video_bed.mp4`; commit + push (main).
2. Creative Claw `add_audio_to_video`: video_url = raw.githubusercontent.com/.../media/epNN/video_bed.mp4,
   audio_url = narration URL, audio_mode "mix", original_volume 1, added_volume 1. check_job → final URL.
3. Metricool `createScheduledPost` (blogId 8435500) at the slot, providers youtube + instagram + facebook,
   media = final URL, videoThumbnailUrl = raw GitHub cover URL, youtubeData type "short", category EDUCATION,
   madeForKids false; instagramData type REEL, isAiGenerated true; facebookData type REEL.
   Caption: 2-line story hook, the lesson + book, "💬 Comment kijiye… kya aapne bhi kabhi aisa kuch try kiya hai?",
   "🔔 Aisi aur dukaan wali baatein ke liye follow karein.", 8 hashtags incl. #DukaanWaliBaatein #Shorts.
4. Update `IDEAS.md` (move idea to Done) and commit.
5. Notify the owner: title, slot, Metricool planner link.
