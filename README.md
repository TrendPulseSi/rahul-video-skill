<p align="center"><a href="https://www.trendpulse.si/?utm_source=github&utm_medium=readme&utm_campaign=banner"><img src="docs/banner.png" alt="One sentence in. A finished reel. By TrendPulse.si" width="100%"></a></p>

<h1 align="center">rahul-video-skill</h1>

<p align="center"><b>Type one sentence to Claude. Get back a finished promo reel.</b><br>Written, voiced, filmed, animated, scored and captioned. Software cost: $0.<br><sub>Free for personal use. <a href="LICENSE">No commercial use without permission.</a></sub></p>

<p align="center">
  <a href="docs/trendpulse-reel.mp4"><img src="docs/btn-watch.png" alt="Watch the reel" width="24%"></a>
  <a href="#proof"><img src="docs/btn-proof.png" alt="See the proof" width="24%"></a>
  <a href="#challenge"><img src="docs/btn-challenge.png" alt="Take the $0 challenge" width="24%"></a>
  <a href="https://www.trendpulse.si/?utm_source=github&utm_medium=readme&utm_campaign=nav"><img src="docs/btn-site.png" alt="Visit www.trendpulse.si" width="24%"></a>
</p>

<p align="center"><img src="docs/preview.gif" alt="Four moments from a finished reel, playing side by side" width="100%"></p>

No editor. No camera. No stock music. No voice actor. No subscription to a video app. **Every second of that reel was made from code**, and the code is right here.

<a name="ask"></a>
<h2><img src="docs/hd-ask.png" alt="Say one sentence" width="100%"></h2>

```text
Use rahul-video-skill to make a 60-second reel about my travel blog.
Finish by asking people to follow along.
```

<a name="proof"></a>
<h2><img src="docs/hd-proof.png" alt="Here's the proof" width="100%"></h2>

Don't take our word for it. Every line below links to something you can open.

| We say | Check it yourself |
|:--|:--|
| It makes a full reel, not a teaser | [Play all 150 seconds, with sound](docs/trendpulse-reel.mp4) |
| The type lands on the exact spoken word | Watch "FREE" hit at 0:48, then read [how it finds each word](scripts/align.py) |
| It films real screens, with real taps and typing | See the tools run from 0:53, then read [the recorder](scripts/rec.mjs) |
| The voice is free and runs on your computer | [voice.py](scripts/voice.py) uses the open [Kokoro](https://github.com/thewh1teagle/kokoro-onnx) model |
| The music is original | There isn't an audio file in this repo. [music.py](scripts/music.py) composes it from maths |
| It never drops a frame | The recorder runs the page on its own clock, one frame at a time. [See the loop](scripts/rec.mjs) |
| The captions follow the rules | [check_kit.py](scripts/check_kit.py) rejects any over 500 characters or without 5 hashtags |
| It's safe to run | Read [what every script does](SECURITY.md), and see [every automatic check](../../actions) |

<img src="docs/numbers.png" alt="The sample reel: 150 seconds long, 4,500 frames drawn, 394 words timed, 22 screen recordings, 19 features shown, $0 spent on tools" width="100%">

<sub>The copy in this repo is smaller so it loads quickly. The original is 1080 x 1920.</sub>

<a name="gallery"></a>
<h2><img src="docs/hd-made.png" alt="Made with it" width="100%"></h2>

| Hook them | Show it working | Make free feel huge |
|:-:|:-:|:-:|
| <img src="docs/still-hook.jpg" alt="Kinetic headline: By the time a trend hits your feed" width="250"> | <img src="docs/still-hook-tester.jpg" alt="The Hook Tester running inside a phone" width="250"> | <img src="docs/still-free.jpg" alt="A burst reading Free for everyone" width="250"> |
| <img src="docs/still-late.jpg" alt="Kinetic headline: You're already late" width="250"> | <img src="docs/still-card-maker.jpg" alt="The Card Maker turning a trend into a post" width="250"> | <img src="docs/still-globe.jpg" alt="The live globe with one million searches in India" width="250"> |

<a name="challenge"></a>
<h2><img src="docs/challenge.png" alt="Your turn. Make a reel for $0. Post it with #ZeroDollarReel" width="100%"></h2>

Make a reel for something you love: your hobby, your art, your team, your dog. Spend nothing. The challenge is for non-commercial reels.

1. Use this skill to make it.
2. Post it anywhere with **#ZeroDollarReel**.
3. [Show it here](../../discussions), with the sentence you typed.

We'd love to feature the best ones on this page. Made something better than ours? Even better. Tell us how.

**Know someone who would love this? Send them this page.** If it made you smile, a star helps the next person find it.

<a name="website"></a>
<h2><img src="docs/hd-site.png" alt="The website is live" width="100%"></h2>

<p align="center"><a href="https://www.trendpulse.si/?utm_source=github&utm_medium=readme&utm_campaign=site_heading"><img src="docs/website.jpg" alt="TrendPulse.si, with its live globe and today's top searches" width="100%"></a></p>

A good reel needs a good topic. **[TrendPulse.si](https://www.trendpulse.si/?utm_source=github&utm_medium=readme&utm_campaign=site)** shows what people are searching for, so you can post while a topic is still climbing.

- **9 countries on one live globe.** The hotter it glows, the more people are searching.
- **6 kinds of trend in one place:** searches, people, hashtags, topics, videos and news.
- **12 creator tools, free for everyone.** No account and no limits.
- **A game that uses real searches.** [Play Hotter or Colder](https://www.trendpulse.si/?utm_source=github&utm_medium=readme&utm_campaign=game#game) and guess which one is bigger.

**Proof it's live. Open any country and see its top searches now:**<br>[United States](https://www.trendpulse.si/trending/united-states?utm_source=github&utm_medium=readme&utm_campaign=countries) · [India](https://www.trendpulse.si/trending/india?utm_source=github&utm_medium=readme&utm_campaign=countries) · [United Kingdom](https://www.trendpulse.si/trending/united-kingdom?utm_source=github&utm_medium=readme&utm_campaign=countries) · [Canada](https://www.trendpulse.si/trending/canada?utm_source=github&utm_medium=readme&utm_campaign=countries) · [Germany](https://www.trendpulse.si/trending/germany?utm_source=github&utm_medium=readme&utm_campaign=countries) · [Australia](https://www.trendpulse.si/trending/australia?utm_source=github&utm_medium=readme&utm_campaign=countries) · [Japan](https://www.trendpulse.si/trending/japan?utm_source=github&utm_medium=readme&utm_campaign=countries) · [France](https://www.trendpulse.si/trending/france?utm_source=github&utm_medium=readme&utm_campaign=countries) · [Brazil](https://www.trendpulse.si/trending/brazil?utm_source=github&utm_medium=readme&utm_campaign=countries)

<a name="tools"></a>
<h2><img src="docs/hd-tools.png" alt="12 free tools" width="100%"></h2>

No account. No limits. Tap one to try it.

<p align="center">
  <a href="https://www.trendpulse.si/?utm_source=github&utm_medium=readme&utm_campaign=tool_01#tools"><img src="docs/tool-01.png" alt="Idea Spinner: a trend, a format, an angle" width="32%"></a>
  <a href="https://www.trendpulse.si/?utm_source=github&utm_medium=readme&utm_campaign=tool_02#tools"><img src="docs/tool-02.png" alt="Hook Tester: score your first line" width="32%"></a>
  <a href="https://www.trendpulse.si/?utm_source=github&utm_medium=readme&utm_campaign=tool_03#tools"><img src="docs/tool-03.png" alt="Teleprompter: look at the lens and read" width="32%"></a>
  <a href="https://www.trendpulse.si/?utm_source=github&utm_medium=readme&utm_campaign=tool_04#tools"><img src="docs/tool-04.png" alt="Trend Card Maker: turn a trend into a post" width="32%"></a>
  <a href="https://www.trendpulse.si/?utm_source=github&utm_medium=readme&utm_campaign=tool_05#tools"><img src="docs/tool-05.png" alt="Script Timer: will it fit 60 seconds?" width="32%"></a>
  <a href="https://www.trendpulse.si/?utm_source=github&utm_medium=readme&utm_campaign=tool_06#tools"><img src="docs/tool-06.png" alt="Thumbnail Tester: see it at real size" width="32%"></a>
  <a href="https://www.trendpulse.si/?utm_source=github&utm_medium=readme&utm_campaign=tool_07#tools"><img src="docs/tool-07.png" alt="Caption Fitter: one caption, six platforms" width="32%"></a>
  <a href="https://www.trendpulse.si/?utm_source=github&utm_medium=readme&utm_campaign=tool_08#tools"><img src="docs/tool-08.png" alt="Prime-Time Clock: where it is evening now" width="32%"></a>
  <a href="https://www.trendpulse.si/?utm_source=github&utm_medium=readme&utm_campaign=tool_09#tools"><img src="docs/tool-09.png" alt="Take-off Meter: is it rising or fading?" width="32%"></a>
  <a href="https://www.trendpulse.si/?utm_source=github&utm_medium=readme&utm_campaign=tool_10#tools"><img src="docs/tool-10.png" alt="Creator Money Math: what could views pay?" width="32%"></a>
  <a href="https://www.trendpulse.si/?utm_source=github&utm_medium=readme&utm_campaign=tool_11#tools"><img src="docs/tool-11.png" alt="Bio Styler: make your bio stand out" width="32%"></a>
  <a href="https://www.trendpulse.si/?utm_source=github&utm_medium=readme&utm_campaign=tool_12#tools"><img src="docs/tool-12.png" alt="Trend Widget: live trends on your site" width="32%"></a>
</p>

<p align="center"><b><a href="https://www.trendpulse.si/?utm_source=github&utm_medium=readme&utm_campaign=tools_cta#tools">Open the 12 free tools</a></b> &nbsp;|&nbsp; <b><a href="https://www.trendpulse.si/?utm_source=github&utm_medium=readme&utm_campaign=demo_cta">Ask for a free 1-hour demo in the Support tab</a></b></p>

<a name="how"></a>
<h2><img src="docs/hd-how.png" alt="How it gets made" width="100%"></h2>

```mermaid
flowchart LR
  A[Your idea] --> B[Hook and script]
  B --> C[Female voiceover]
  C --> D[Every word timed]
  D --> E[Real screens filmed]
  D --> F[Kinetic type and motion]
  D --> G[Original music and effects]
  E --> H[Finished reel]
  F --> H
  G --> H
  H --> I[Covers, captions, SEO keywords]
```

The voice comes first. Every word, whoosh and scene change then lands on the moment it is spoken.

<a name="get"></a>
<h2><img src="docs/hd-get.png" alt="What you get" width="100%"></h2>

- **The reel:** 9:16, 1080 x 1920, 30 frames a second, at the length you ask for
- **Covers:** two or three, ready to post
- **Captions:** Instagram, Threads and Facebook, each under 500 characters with five hashtags
- **YouTube:** title, description and tags
- **SEO keywords:** one list for every platform

<a name="start"></a>
<h2><img src="docs/hd-start.png" alt="Add it to Claude" width="100%"></h2>

1. Click **Code**, then **Download ZIP**, and unzip it.
2. Zip the folder that holds `SKILL.md`, and add it to Claude as a skill.
3. Ask for a video.

<details>
<summary><b>Run the scripts yourself</b></summary>

You need Python 3, Node 18 or newer, ffmpeg, and Chrome or Chromium. The first setup downloads about 350 MB.

```bash
bash scripts/setup.sh my-video
cd my-video
python3 voice.py && python3 align.py
bash render.sh my_reel.mp4
```

That renders the starter once you remove its phone scene, or write `clips.mjs` and run `node rec.mjs` first to film a page for it.

</details>

<details>
<summary><b>What's inside</b></summary>

| File | What it does |
|:--|:--|
| [SKILL.md](SKILL.md) | The creative process Claude follows, from hook to posting kit |
| [voice.py](scripts/voice.py) | Records the script and fits it to the exact length |
| [align.py](scripts/align.py) | Finds when each word is spoken |
| [rec.mjs](scripts/rec.mjs) | Films web pages frame by frame, with taps, typing and scrolling |
| [lib.js](assets/lib.js) | The kinetic type and motion helpers |
| [film.mjs](scripts/film.mjs) | Draws every frame of the reel |
| [music.py](scripts/music.py) | Composes the music and sound effects, and mixes the voice |
| [check_kit.py](scripts/check_kit.py) | Checks the captions, titles and tags |
| [Full example](references/example-trendpulse-scenes.js) | Every scene from the TrendPulse reel |

</details>

<details>
<summary><b>Questions people ask</b></summary>

**Is it really free?** The tools it uses are. You need your own access to Claude.

**Does it only work for TrendPulse?** No. It works for any website, app or topic. TrendPulse is the example.

**Can it film my live website?** If Claude can open it. If not, give it your project files or screenshots.

**Is the voice a real person?** No, it's an AI voice.

**Can I use it for my business or for clients?** Not without written permission. It's free for personal and learning use. For commercial use, contact [Goldmine Management Inc.](https://www.goldminemanagement.com/contact)

</details>

<a name="safe"></a>
<h2><img src="docs/hd-safe.png" alt="Safe by design" width="100%"></h2>

- Only the owner can change this repo. Everyone else can only suggest.
- Main package versions are locked, and [setup stops](scripts/setup.sh) if a voice file isn't the exact one we tested.
- The scripts run where you run them, and don't upload your video.
- Every change here is checked automatically for passwords, keys and customer data.
- The skill tells Claude to use real facts, label free and paid correctly, and never invent reviews or numbers.

## License and credits

**Non-commercial use only.** Free for personal and learning use. You can't use this skill, or videos made with it, for business, client work or resale without written permission from [Goldmine Management Inc.](https://www.goldminemanagement.com/contact) See [LICENSE](LICENSE).

Copyright 2026 Rahul, Goldmine Management Inc.

**Made with [Claude](https://claude.com).** Rahul directed it. Claude wrote the code, the reel and this page.

Voice by [Kokoro](https://github.com/thewh1teagle/kokoro-onnx). Type set in Anybody and Hanken Grotesk.

<p align="center"><b>Find your next idea at <a href="https://www.trendpulse.si/?utm_source=github&utm_medium=readme&utm_campaign=footer">www.trendpulse.si</a></b><br>Thank Rahul by following Goldmine Management Inc and TrendPulse.si on Instagram and Facebook</p>
