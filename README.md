<p align="center"><img src="docs/icon.png" width="96" alt="Prompt Vault"></p>

# Stable Diffusion WebUI Prompt Vault

**Version 1.1.0** · [CHANGELOG](CHANGELOG.md)

A prompt workbench for **Stable Diffusion WebUI Forge**, **reForge** and **Forge Classic (Neo)**:
a searchable tag library, saved prompts and history, and three local AI helpers (TIPO,
Qwen-VL and the WD14 tagger) in one tab.

![Muse on Forge Neo: the idea card over txt2img](docs/muse-forge.webp)

## Features

- **Editor.** A positive and a negative prompt, pulled from and sent to txt2img or img2img, each with a
  copy button; duplicate tags are dropped on the way.
- **Tag library.** 4,900 tags in 24 categories. Click a tag to add it, click again to
  remove it; tags already in the prompt are lit.
  - **Search** across the whole library.
  - **Right-click** an added tag to change its weight: `(tag:1.2)`.
  - **Shift+click** sends a tag to the other prompt. Tags of the *Negative* categories go
    to the negative prompt by themselves.
  - **Hide NSFW** hides the categories with NSFW in their name, for when the screen is shared.
- **Library editing, no reload.** Add, rename, move and delete tags, groups and
  categories; import and export the library as JSON.
- **Suggestions while you type**, from your library and about 10,000 Danbooru tags.
  **🔍 Check tags** lists the tags that are neither (typos, made-up tags) and adds them to
  the library in one click.
- **🗂️ Arrange** puts the tags of the editor in the usual order (quality, who, body, face,
  clothes, pose, place, time, light, colour, camera, style) and drops duplicates. It knows
  what each tag is from your library's categories and the Danbooru vocabulary, so it is
  instant; **✍️ Qwen → Arrange tags** does the same with the model, and also merges
  near-duplicates, drops contradictions and fixes misspelt tags.
- **💡 Muse idea** puts an idea from Muse (with the filters set on its card) in the editor.
- **Saved prompts**: the positive and negative prompt under a name, with a thumbnail.
- **History**: the prompts of your last generations, one click from coming back.
- **🌱 TIPO** turns a few tags or a short idea into a full prompt.
- **✍️ Qwen** rewrites a prompt: tags into a paragraph, a paragraph into tags, any
  language into English, or any instruction ("make it night time").
- **🏞️ Image → Prompt**: exact Danbooru tags with WD14, a description with Qwen, or both.
  An image made by the WebUI gives back its own prompt with 🧾.
- **Send to Prompt Vault**: a button with the extension's icon under the txt2img and
  img2img galleries, next to the WebUI's own "send to" buttons. It takes the image shown
  there to Image → Prompt; read it, or take back the prompt saved in it.

  ![Send to Prompt Vault, under the txt2img gallery](docs/send-to-vault.webp)

  ![Image → Prompt with a picture loaded](docs/image-prompt.webp)

  ![The Vault tab, with its icon](docs/vault-tab.webp)

  ![The library](docs/library.webp)

- **💬 Qwen Chat**, a small assistant on the Qwen model of the Vault tab: a **Chat** tab on Muse's
  card, and the same conversation in the Vault tab's *Qwen Chat* window. It talks like a chat model
  (it remembers the conversation, the answer appears as it is written, ■ stops it, ↻ asks again).
  - **✨ Enhance my draft** and **✍ Write for me**, above the box: Qwen rewrites what you wrote
    (clearer, more specific, in your words and language), or writes your next message from the
    conversation (what is in the box is its hint). It lands in the box, not sent: read it, change it,
    send it, or **↩ Undo**.
  - **Edit and versions**: ✎ Edit (or double-click) one of your messages and Qwen answers the new
    words; ↻ Again on any answer gives a new one. Nothing is lost: **‹ 2/3 ›** under a message goes
    back to an earlier version, with the conversation that followed it. Saved and exported with them.
  - **Files**: images (png, jpeg, webp) are shown to a model that sees; **PDF** files are read page by
    page; **JSON**, text
    and Markdown files are read into the conversation. Add them with 📎, paste them or drop them (100 MB
    at most). **A long file** (a PDF of hundreds of pages, about 1000 at most) is kept whole, and each turn
    the model reads what fits in its context: all of it when it fits, else the pages you ask for by number
    ("page 57", "pages 10-14", "trang 12") and the pages most about your question, with their page
    numbers. A question about the whole of it ("summarize", "the main points", "tóm tắt"…) first has it
    read part by part, each part summed up into notes (once; the file's chip then says *read*), and the
    answer comes from those notes and the pages on the question. The bigger the Context in Muse → ⚙,
    the more pages at once and the fewer parts.
  - **Scanned PDFs (OCR)**: a page with no text in it (a scan, a photo of a page) is read by the model in
    use when it sees (a vision projector is chosen in Muse → ⚙): page by page before the answer, every
    letter and accent as printed, tables as rows, *Reading the scan of book.pdf: page 12 (12 of 80)…*.
    A PDF with text and scanned pages mixed is read the same way, only its scanned pages by the model.
    ⏹ Stop keeps what was read and the rest is read with the next message; once all is read the PDF
    itself is no longer kept, only its text, which then works like any long file. A few seconds to a
    minute a page, depending on the model. Off in Settings → Prompt Vault: then a scanned PDF is shown as
    the images of its first pages.
  - **The prompt you work on**, read with your message when you choose it: Muse's idea, the Vault
    editor or txt2img's prompt ("make it rainy and at night").
  - **An answer, put to use**: Copy, → Vault, → txt2img, → Muse (as *Your prompt*, to build an idea
    around). The prompt in a code block is taken, or the whole answer; minor-related words are left out.
  - **Kept only while the WebUI runs**: closing its terminal ends every conversation. **💾 Save** keeps
    one (in `prompt_vault/chats/`, and as it goes on); 📂 opens a saved one; **⇩ .md / .json** export
    it; a JSON export can be imported again.
  - **Presets**, how the assistant behaves: 🎯 Assistant (prompts, fixes, negative prompts, translation,
    settings help), 🏷️ Tagger (Danbooru tags only), ✍️ Natural prompt (sentences for Flux, SD3.5,
    Qwen-Image), 🎬 Video motion (what moves in an img2vid clip, for Wan, Hunyuan, LTX, FramePack, with
    a negative prompt), 🎨 Art director (concepts, character sheets, storyboards) and 📜 Story & roleplay.
    Pick one under *Start as* in a new conversation, or in **⚙**; change its text there, **💾 Save as
    preset** to keep yours, **★ Default** for new conversations.
  - **⚙ System prompt**, per conversation.
  - **🔎 Verify**, above the box: before you see an answer, the model writes a draft, picks what in it
    could be wrong or out of date (and which checkpoints or LoRAs it names), looks that up, then writes the
    answer corrected, citing its sources as [1], [2] (click to open). Where the sources and the draft
    disagree, the sources win. It looks things up on:
    - **the web**: *Auto* tries **Tavily** first if you give it a key (a search made for AI: each result
      comes with the passages of its page on the question; free plan, 1000 credits a month, 2 a search),
      then your own SearXNG if you set its address, then Brave Search if you give it
      a key (free plan, 2000 searches a month), then DuckDuckGo, then DuckDuckGo's lite page when the
      first asks for a captcha (it does to bots, often); Wikipedia when nothing comes back. A source that
      blocks is named under **Could not**.
    - **the pages themselves**: the top 3 results are opened and only their parts about the question are
      kept, not menus or scripts (📖 in the list); the rest give their one-line snippet.
    - **Civitai**, for a checkpoint or LoRA: its kind, base model, trigger words and what its page says.
    - **Danbooru**, for the tags of its prompts: the ones that do not exist, and what is close.

    A question of fact (numbers, versions, models, samplers, CFG, "which", "how many"…) is searched even
    when a small model plans nothing. **🔎 Checked** under the answer shows what was looked up, the
    sources, the tags it fixed and the first draft. Slower (two passes, the searches and the pages); only
    the search words, the model names and the pages read leave the computer. Settings → Prompt Vault:
    the search engine, SearXNG's address, Brave's key, reading pages, Civitai and Danbooru on or off.
  - **🌐 Web search** preset: a search engine that answers. Every message is searched first (the plan
    sees the conversation, so "and its sampler?" is searched in full, with the year for what changes),
    the best pages are read, and the answer comes from them with [n] sources and the useful links at the
    end. No draft first, so it is quicker than Verify. When the message is about a person, place, thing or
    event, **2 or 3 pictures** of it show under the answer (from Tavily, Wikipedia, the pages read and your
    SearXNG; logos, icons and the same picture twice left out), each opening the page it came from. They
    are fetched and made small here, so they show even from sites that forbid showing them elsewhere, and
    stay with the conversation. With 🔎 Verify, pictures come when the message asks for them ("show me",
    "photos of", "cho mình xem ảnh…"). Off in Settings → Prompt Vault. **💬 General assistant** is for anything, not
    only images; **🌍 Translator** translates both ways (Vietnamese and English unless you name another).
  - **🚫 Banned words**, in ⚙, for every conversation: one word or phrase a line (＋ *Common clichés*
    adds the words AI writing leans on: tapestry, testament, delve…). A single word is blocked while
    Qwen writes; a phrase or another form of a word is asked to be avoided, and ⚠ marks an answer that
    used one anyway. Tags with a banned word stay out of what → Vault, → txt2img and → Muse send. What the assistant will write
    is up to the model: nothing here filters or refuses; a model that refuses needs another model.
  - **📏 Length**, beside 🔎 Verify: how long the next answers may be, from the usual one (Settings →
    *longest answer*, up to 32K now) to 2K–32K tokens or **Max**, all the context has left once the
    conversation is in. A longer answer leaves less room for the earlier messages.
  - **⏩ Continue** on the last answer: it is carried on where it stopped, in the same message. An answer
    cut at its length says *cut at its length* and its Continue lights up.
  - **✎ on an answer** (or double-click it): change the model's answer by hand. From then on the model
    reads it as you left it, so a fixed fact, a trimmed paragraph or a story turned your way stays. It is
    marked *edited*, and **↩ Original** brings back what the model wrote. Cut an answer short and ⏩
    Continue to have the model go on from your words.
  - **⏪ Rewind** on one of your messages: everything after it is removed for good, and it is answered
    anew (↻ Again keeps the earlier answer as a version; Rewind does not).
  - **🗜 Compact** and **📝 Wrap up**, beside the Context meter: Compact sums up the older part of the
    conversation and takes it out of the model's memory, the last messages staying as they are (the
    summary and the old messages stay folded at the top). Wrap up writes out what the conversation came to
    and opens a new conversation, with a clean memory, that starts from that alone. At 90% the
    conversation compacts by itself before the answer (Settings → Prompt Vault, on unless turned off).
  - **Context**, under the box: how much of the model's context the conversation takes (an estimate),
    green, then amber from 75%, red when full. The context is Muse → ⚙ → *Context* (8192 tokens unless
    changed), less what is kept for the answer (*longest answer*, three times that when the model thinks
    first). With auto-compact off, when it is full the oldest messages are left out, and the card says
    how many. They are left out in steps, not one a turn, so the start of what the model reads stays the
    same and llama-server answers from its cache instead of reading the whole conversation again.
  - **Thinking models** (Qwen3.5, Qwen3.8 27B…): with *Let it think first* on (Muse → ⚙ → Qwen model),
    the reasoning streams in a dim box and folds into **💭 Thought** above the answer; it never gets into
    the answer, a copy or a prompt. Off, such a model answers at once. Qwen3-VL Instruct does not think.
    A newer model needs a recent llama.cpp build.

  <img src="docs/qwen-chat.webp" width="340" alt="A new chat on Muse's card, with the ready-made roles to start from">
- **💡 Muse**, a floating button on every tab that gives prompt ideas when you ask
  (click it, or `Alt+M`), or by itself every 5–30 minutes with the clock on its card
  (never while an image is generating).
  - **Three filters**: *Theme* (39: Portrait, Fashion, Film, Horror, Street, Home, Food,
    Architecture, Nature, Creature, Myth, Sci-fi, Sports, Party, Bath & shower, Bedroom,
    Fantasy, Gym, Hotel, Office, Outdoors, Studio, Travel, Countryside, Historical,
    Post-apocalypse, Steampunk, Seafaring, Music & stage, World cities, Retro 80s-90s,
    Holidays, Red light, Kitchen, Living room, Balcony, Garden, Restroom, School), *Cast*
    (no humans, 1girl, 1boy, 1girl 1boy, 2girls, 2boys, girls 3+, boys 3+, 1boy + girls
    (harem), 1girl + boys (reverse harem), mixed group, furry, kemono, human + furry, myth &
    fantasy beings, monsters, sci-fi beings, animals; groups of 3, 4, 5
    or 6+, with their count tags written for you: `1boy, 3girls, multiple girls, harem`) and *Level*
    (SFW, suggestive, nude, explicit; the last three stay locked until NSFW is on). Each
    choice shows how many scenes it leaves: about 4,100 scenes, nine places per theme with
    three spots each (a café's window seat, counter and terrace, each with its own Where and
    Detail), so every theme, cast, level and group size goes with every other 27 times. The
    one thing that cannot be is greyed out with the reason: *No humans* and *Animals* are SFW only,
    *Red light* is NSFW only and *School* is SFW only.
  - **Beings**: *Myth & fantasy* (vampire, elf, dark elf, demon, succubus, angel, fallen angel,
    kitsune, oni, mermaid, dryad, centaur, lamia, harpy, dragon girl, orc, minotaur, pixie,
    gorgon…), *Monsters* (werewolf, Frankenstein's monster and his bride, zombie, ghost, mummy,
    gargoyle, golem, lich, slime girl, arachne…), *Sci-fi beings* (android, gynoid, robot,
    cyborg, mecha musume, mecha, alien, hologram…), *Animals* (real ones, SFW only). The
    Creature theme has twelve places for them: a vampire castle, a werewolf forest,
    Frankenstein's lab, a demon realm, a celestial sanctuary, a dragon roost, an elven grove,
    an orc war camp, a pixie garden, a robot factory, an alien world, a wildlife reserve.
  - **When**: the hour and the sky, for every spot that has one (outdoors, or a room with a
    window, a balcony, a skylight): `morning, clear sky`, `night, rain`, `evening, snowing`.
    Every Where says `outdoors` or `indoors`. The other parts follow the sky: no golden hour
    at night, no sunbathing in the rain, no starry sky at noon; a desert gets no rain, a
    night market no morning. Lock the When part and roll the rest, or the other way round.
  - **Tags, never sentences.** Every part is written the way a prompt is: `sitting by window,
    holding cup`, not "she sits by the window holding her cup"; no "she in…, he in…".
  - **Act and Kink**, a second tier of filters once NSFW is on: what happens in the scene.
    *Act* picks the family of the explicit act: vaginal, anal, oral, hands & body (handjob,
    fingering, paizuri, tribadism…) or solo. A position ("doggystyle", "mating press") is
    penetration without saying where: vaginal or anal, as the Act filter says.
    *Kink*, 32 of them: BDSM, bondage, toys, fluids, breeding & x-ray, pregnancy & lactation,
    anal, oral, femdom, feet, pet play, costume play, exhibitionism & voyeurism, hypnosis &
    mind control, watersports, scat, latex & fetish wear, bites & marks, size difference,
    small dom big sub, big dom small sub, muscle growth, transformation, inflation & bulge,
    belly inflation, male pregnancy, chastity; tentacles, slime, monsters, corruption and blood & bites only in the
    themes they belong to.
    A kink goes with the act: an x-ray shows the womb with vaginal sex, the rectum with anal,
    the throat with a blowjob, and never a womb with a blowjob. Breeding works for 2boys and
    2girls too (male pregnancy, knotting; a strap-on). A kink that is an act of
    its own (footjob, pegging, golden shower) takes the Doing's place. Casts and acts a kink has
    nothing for are greyed out with the reason.
  - **Body**, a part of every NSFW idea: breasts, nipples, pussy, pectorals, chest hair,
    penis, body hair, prosthetics on androids and in Sci-fi; for anthros the anatomy of their
    kind (canine knot and sheath, flared equine, spiked feline, ribbed or scaled reptile,
    hemipenes, multiple breasts…). A switch in the settings turns it off.
  - **Futanari**: Futa, Futa + girl and Futa + boy casts, NSFW only.
  - **Furry**: 34 kinds of anthro (canines, felines, hooved, rodents, bears, birds, sharks,
    orcas and dolphins, reptiles, dragons), each with its own body (stripes, spots, mane,
    horns, antlers, scales, feathers, wings, fins…) and anatomy, written as tags:
    `1furry, solo, anthro female, fox, orange fur, fluffy tail`. **Human + furry** puts a
    human and an anthro in one frame: `1furry, interspecies, 1girl, anthro male, human with
    furry, wolf, grey fur…` (`human on furry` or `furry on human` when explicit). A werewolf
    is a monster, not a furry: it is a non-human.
  - **Pose** comes from the library's pose groups, for a woman or a man, and fits what the
    idea is doing and where: no "lying on back" for someone riding, no sprinting in a
    restroom, no heroic stance in a kitchen. **Style**, a fifth filter, swaps the
    scene's styles for families of the library's Style & Medium category (pixel art,
    silhouette, vaporwave, stained glass, double exposure, anime eras…).
  - **Save** keeps the idea in the Vault tab's Saved prompts.

  <p><img src="docs/muse-card.webp" width="300" alt="The compact Muse card">
  <img src="docs/muse-filters.webp" width="520" alt="The Theme filter, with how many scenes each choice leaves"></p>

  ![Muse settings, wide](docs/muse-settings.webp)

  - **Red light**, a theme with no SFW side: brothel parlor, strip club, love hotel, BDSM
    dungeon, red-light windows, massage parlor, private club, peep show, adult film set.
  - **Every idea is a scene**, so its parts belong together, in groups on the card:
    *Character* (who, job, wear, build, skin, body), *Face* (hair colour and style, by sex;
    eyes, colour and details; eyebrows, nose and lips; makeup; accessories; expression;
    mouth; gaze), *Action* (pose, doing, kink, effects), *Scene* (detail, where, when),
    *Light* (the scene's source, natural light, quality, mood, support light, volume),
    *Camera* (shot size, angle and tilt, viewpoint, framing and lens) and *Look* (colour &
    grading, style). Each group shows a row per part, and the parts this idea left out as
    small **+** chips that draw them. **✕** takes a part you do not want out of the idea (its
    **+** chip brings it back), **↻** draws one part again, **🔒** keeps it for the next
    idea (same scene). Every part has fifteen and more values to roll through, and ↻ never
    brings back what the part has already been until every other one has come. **Settings → Parts** turns whole groups off (Looks, Animals, Job,
    Action, Light, Camera, Color & grade, Style): off, a group is gone from the card and the
    prompt, the scene's own light or camera too, and the idea on the card follows at once.
    Small parts are drawn only where they add something: no "grin" when the Doing already
    smiles, no gaze when it already says where the eyes are, no angle the shot already gives.
  - **Animal**: now and then a real animal with the people of an SFW idea, one that fits
    the theme (a cat on the lap at home, a dog on a leash in the street, a horse in the
    countryside, a raven in a horror scene).
  - **Job**: now and then an idea has an occupation that fits its theme, real (nurse, chef,
    barista, firefighter, detective, pilot, DJ, astronaut…) or not (knight, wizard, witch,
    necromancer, bounty hunter, netrunner, dragon rider…), and then the Wear, the accessories
    and the effects are the job's: a wizard's robe, staff and glowing runes. Fiction stays in
    its own worlds: knights and witches only in Fantasy and Myth, netrunners and mecha pilots
    only in Sci-fi, airship pilots only in Steampunk, samurai and geishas in Historical.
  - **Generate in txt2img** writes the idea in txt2img and presses its Generate button: your
    model, sampler, size and negative prompt as they are. The image comes back on the card.
    **Settings → Send → Generate in** switches it to img2img (with the input image you put
    there); the button says which tab it uses.
  - **Send to txt2img, img2img or the Vault editor** right from the card, replacing or
    appending. Muse writes the positive prompt only: your negative prompt stays yours.
  - **Your prompt**, a box under the filters, in one of two ways:
    - *Keep in front*: what every idea should start with (`masterpiece, best quality,
      <lora:name:0.8>`). New ideas never touch it; Send, Generate, Copy and Save put it in
      front of the idea, joined by a comma.
    - *Build around*: tags you already have, and Muse builds the whole prompt around them.
      It reads each tag into its part (`red hair` → Hair, `bikini` → Wear, `beach` → Where,
      `sunset` → When, `1girl` → the cast), picks a scene that has your places and doings,
      and draws the rest to fit: no job's uniform over your bikini, no grin over your smile.
      Your parts carry a 🌱 on the card; ↻ on one gives it back to Muse. LoRAs, weighted tags
      and what no part takes stay in front, as you wrote them. Enter in the box: a new idea.
      The filters still hold: with Theme set to Kitchen, `beach` stays your tag in a kitchen.
  - **Write a part yourself**: double-click any part on the card and type; Enter keeps it
    (locked, with a ✎), Esc does not. Double-click a **+** chip to write a part the idea
    left out (a single click still draws it).
  - **Tag suggestions while you type**, the same as the Vault tab's (your library and about
    10,000 Danbooru tags): in Your prompt, in a part you write, and in the card's prompt.
    **Settings → Prompt Vault** can add them to the txt2img and img2img prompts too (off by
    default, and left off when the tag autocomplete extension is installed).

    ![Tag suggestions in Your prompt, Build around](docs/muse-suggest.webp)
  - The tools of the Vault tab, on the card: **Arrange** (the library, instant, or Qwen),
    **Describe** (Qwen writes a paragraph from the tags, after them or instead of them) and
    **TIPO**. They use the models already set up for the Vault tab.
  - Edit the prompt before sending, step back through the last 500 ideas with ‹ › (the
    bin next to them, or the settings, clears that history), keep
    words out with **Never use**, give the button your own **avatar**, drag it anywhere.
  - **⤢ Wide card** (on a window 760 px or wider): the parts on the left, the whole prompt
    on the right; the settings in two columns. Muse remembers it.
  - NSFW ideas are adults only: every one carries `mature`, and minor-related words are
    dropped from any scene.

![The AI tools](docs/ai-tools.webp)

## Your data is safe

The library, saved prompts, history and Muse's settings live **outside the extension**, in a
`prompt_vault` folder in the WebUI folder (**Settings → Prompt Vault** can move it).
Updating or reinstalling the extension never touches them.

- Every save goes to a temporary file first and then replaces the real one, so a crash in
  the middle of a save cannot leave a broken file.
- The last 20 versions of the library are kept in `prompt_vault/backups`.
- **🧺 Add missing default tags** (in *Edit the library*) adds what a newer version of
  the default library has and yours does not. It removes nothing.

**Coming from the first versions?** Those kept the library inside the extension's own
folder (`prompt_vault.json`). On first start, the newest `prompt_vault.json` found in
`extensions/` becomes your library, tags you added included; the old file is left as it
was. Install this version, start the WebUI once, check your tags, then delete the old
extension folder. Keep the two from being enabled at the same time: both would add a
*Prompt Vault* tab.

## Installation

**Extensions → Install from URL**, paste this repository's URL, **Install**, then restart
the WebUI. Or clone it into `extensions/`. Or take the zip of a
[release](https://github.com/sca-285/sd-webui-prompt-vault/releases) and unzip it into
`extensions/` (it makes the `sd-webui-prompt-vault` folder).

Updating: **Extensions → Check for updates**, or a newer release zip over the old folder.
Your library, saved prompts and Muse's settings live in `prompt_vault/` in the WebUI
folder, outside the extension, so an update never touches them.

The library, the editor, saved prompts and history need nothing more.

### The AI models: download them first

Each AI tool needs its model files. **Download them yourself with a browser or a download
manager** before the first use: it is much faster than letting the extension fetch a 1 GB
file over one connection while you wait, and a broken download can be resumed. Direct
links for every model are in **[SETUP_AI.md](SETUP_AI.md)**. The short version, for the
recommended models:

| Tool | Download | Put it in |
|---|---|---|
| WD14 | [model.onnx](https://huggingface.co/SmilingWolf/wd-swinv2-tagger-v3/resolve/main/model.onnx) and [selected_tags.csv](https://huggingface.co/SmilingWolf/wd-swinv2-tagger-v3/resolve/main/selected_tags.csv) (~470 MB) | `models/prompt_vault/wd14/wd-swinv2-tagger-v3/` |
| TIPO | [TIPO-500M-ft-F16.gguf](https://huggingface.co/KBlueLeaf/TIPO-500M-ft/resolve/main/TIPO-500M-ft-F16.gguf) (~1 GB) | `models/prompt_vault/tipo/` |
| llama-server (for TIPO and Qwen) | from [llama.cpp releases](https://github.com/ggml-org/llama.cpp/releases): the zip for your GPU, and for NVIDIA also the matching `cudart-…` zip | unzip both into one folder, e.g. `H:\AI\llama.cpp\`; paste the path of `llama-server.exe` in Settings |
| Qwen-VL | two files of one size: `Qwen3VL-4B-Instruct-Q8_0.gguf` and `mmproj-Qwen3VL-4B-Instruct-F16.gguf` from [Qwen3-VL-4B-Instruct-GGUF](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct-GGUF/tree/main) | any folder, e.g. `models\VLM\`; paste both paths in Settings |
| or another chat model | any .gguf llama.cpp runs: **Gemma 3**, **Mistral Small 3.x**, **GLM-4.x**, Llama, Phi, their abliterated versions; with its `mmproj-….gguf` to read images, or alone for words only | the same folder; pick it in Muse → ⚙ |

Which zip fits your GPU, which Qwen size fits your VRAM, and how to check that it all
works: **[SETUP_AI.md](SETUP_AI.md)**, sections 1 and 2.

**Other families than Qwen.** The chat, Describe and the prompt tools run on whatever model is chosen:
Qwen, Gemma, Mistral, GLM, Llama or Phi, told from what the .gguf says about itself (Muse's list shows the
family before each name, the chat names it). Its vision projector is matched by family and size, never
another family's; a model without one reads words only (no images, no Describe). *Sampling* in Muse → ⚙
uses what the family is made for (Gemma 1.0, Mistral Small 0.15, GLM 0.6, Qwen 0.7, with their top-p and
top-k), or your own temperature. llama-server is started with `--jinja`, so each model's own chat template
is used.

**Choosing the model on Muse's card.** Put the model's `.gguf` and its `mmproj-*.gguf` in
`models/VLM` (a folder of their own inside it is fine), then **Muse → ⚙ Settings → Qwen model**:
pick the **Model** from the list, and the **Vision** projector that came with it is picked for you;
**Lives in** says where it runs (below). The choice is saved in the WebUI's settings and takes effect
at once.

**Models on another drive.** The same section of Muse's settings has two folders (also in *Settings →
Prompt Vault*): **Qwen in**, one or more folders of Qwen `.gguf` files on any drive, separated by `;`
(`D:\AI\VLM; E:\LLM`; `models/VLM` is looked through as well), and **WD14, TIPO**, the folder of
Prompt Vault's own models (empty: `models/prompt_vault`). Moving WD14 or TIPO: move their `wd14` and
`tipo` folders there yourself, then set the new place. The two path boxes in Settings still work for a
file anywhere else.

**VRAM or RAM.** *Lives in* on Muse's card, or *Settings → Prompt Vault (Qwen / llama-server) → Where Qwen lives*: **Auto** (the
default) puts as many of the model's layers on the GPU as fit in the free VRAM, less what it leaves for
Stable Diffusion (4 GB by default), and the rest in RAM; **KV cache in RAM** keeps the conversation's
memory in RAM; **Low VRAM** puts half the layers (or a mixture-of-experts model's experts), the context
and the vision part in RAM; **RAM only** uses no VRAM at all (slow). These need a recent llama.cpp; an
older one is started without them, and the console says so.

**Context, its memory, and stretching it.** Muse → ⚙ under *Lives in*:
- **Context**: 4K to 128K tokens. The line below says what its memory (the KV cache) takes, worked out
  from the model's own file: its layers and attention heads, Gemma's sliding-window layers (which keep
  only the last 1024 tokens), hybrid models such as Qwen3.5 (only some layers keep a cache).
- **KV cache**: *f16* exact; *q8_0* half the memory with no loss you can see, the one to pick for a long
  context; *q4_0* a quarter, some loss. A quantized cache needs flash attention (next).
- **Flash attn**: attention worked out in tiles instead of one big table: less VRAM for a long context,
  faster. *Auto* leaves it to llama-server (recent builds turn it on where the GPU supports it) and turns
  it on for a q8_0 or q4_0 cache; *On* always; *Off* if a model answers garbage with it (an old GPU or
  build). A llama.cpp from before mid 2025 takes `-fa` without on/off: it is started that way by itself.
- **RoPE**: a context longer than the model was trained for. *Auto* stretches it with YaRN (Qwen3: 32K or
  40K trained, 128K stretched), *Off* holds the context to what the model was trained for. Gemma 3,
  Mistral Small 3 and GLM-4 are trained for 128K and never need it; a file that says it is stretched
  already is never stretched again. YaRN costs a little quality on short texts, so stretch only when
  the conversations are that long.

llama-server's own *context shift* is never needed: every request leaves room for its answer.

Keep the file names as they download. Then check the model choices in **Settings →
Prompt Vault (WD14 tagger)**, **(TIPO)** and **(Qwen / llama-server)**.

If a WD14 or TIPO file is missing, the extension still downloads it the first time a
button needs it; the console shows the progress.

The extension installs `onnxruntime` for WD14 when nothing provides it yet. Qwen and
TIPO run in llama-server, a separate program: nothing else is installed into the WebUI.

## Memory

- The AI models load when a button needs them and are **freed after a few idle
  minutes** (Settings). **⏹️ Stop all AI models** frees them at once.
- **Stop on Generate** (Settings → Prompt Vault → Memory, off by default): the chat model, TIPO and WD14 are
  stopped as txt2img or img2img starts, so a GPU that cannot hold both gives the checkpoint all its VRAM. They
  start again the next time they are used.
- Qwen and TIPO **never run together** by default.
- While Qwen loads, the checkpoint can leave VRAM and come back afterwards (on by default).
- WD14 runs on the CPU.
- A llama-server left running by a WebUI that crashed is stopped at the next start.

## Settings

**Settings → Prompt Vault**: the data folder, suggestions, history, hiding NSFW by default,
showing Muse at all. Everything else about Muse is on its own panel.
**Prompt Vault (Qwen / llama-server)**, **(TIPO)** and **(WD14 tagger)**: the models and
how they run; see [SETUP_AI.md](SETUP_AI.md).

## Files

```
prompt_vault/            (in the WebUI folder)
├─ library.json          your library
├─ prompts.json          saved prompts
├─ history.json          history
├─ backups/              earlier versions of the library
├─ chats/                Qwen Chat conversations you saved
└─ muse/
   ├─ state.json         Muse's settings
   ├─ avatar.png         your avatar, if you chose one
   └─ scenes/            scenes of your own (optional)
models/prompt_vault/
├─ tipo/
│  └─ TIPO-500M-ft-F16.gguf
└─ wd14/
   └─ wd-swinv2-tagger-v3/
      ├─ model.onnx
      └─ selected_tags.csv
```

## One vocabulary

Muse and the Vault tab share the library. Muse takes its poses and style families from the
library's Pose and Style & Medium categories, so what you add there turns up on its card; the
library ships with everything Muse knows (furry kinds and features, kinks, anatomy, poses by
sex, specialised styles, sex positions). Coming from an earlier version: **Edit the library →
🧺 Add missing default tags** brings these into your library without touching your own tags.

## Muse scenes of your own

Put JSON files in `prompt_vault/muse/scenes/`; the shipped ones in `data/muse_scenes/` are
examples. A file holds scenes; every entry of a list must suit every entry of the other
lists *of the same scene*, and the ideas stay coherent.

```json
{
  "theme": "Festival", "rating": "sfw",
  "styles": ["film still, 35mm"],
  "scenes": [
    {"title": "Night market", "mood": ["happy", "calm"],
     "subjects": {"1girl": ["yukata, hair ornament"], "1boy": ["jinbei"],
                  "1girl1boy": ["yukata, jinbei"]},
     "gestures": ["looking up"],
     "actions": ["holding candy apple", "looking up, fireworks"],
     "settings": ["summer festival, night, food stalls"],
     "lighting": ["paper lantern light"],
     "camera": ["cowboy shot"],
     "details": ["fireworks, night sky"]}
  ]
}
```

- `subjects` is keyed by cast: `none`, `1girl`, `1boy`, `1girl1boy`, `2girls`, `2boys`,
  `girls`, `boys`, `harem`, `reverse`, `mixed` (groups of 3 and more), `furry`, `kemono`,
  `mythic`, `monster`, `synth`, `animal`, `nonhuman`.
  Muse writes the cast's own tags in front (`1girl, solo`; for a group, its count tags).
- `wear` is what people wear there: `{"f": ["sundress", ...], "m": ["linen shirt", ...]}`, one
  woman's and one man's; Muse puts it together for the cast (a couple, two girls, a group).
  `jobs`, `hair`, `eyes`, `builds`, `colors`, `angles` and the other parts can be given too;
  what a scene leaves out comes from Muse's own lists (lib_vault/looks.py).
  `group` is a group that writes its own count tags.
- `sizes` (3, 4, 5, 6 for 6+) says which group sizes a scene suits, e.g. `[3]` for a
  threesome; a mixed group is 4 or more.
- `rating` is `sfw`, `suggestive`, `nude` or `explicit`, for the file or per scene.
- `mood` picks the faces: calm, happy, serious, tense, melancholy, cool, playful, shy,
  sultry, passion, afterglow. Or list your own `expressions`.
- A list a scene leaves out comes from the file (here `styles`).
- Any list can be given by cast too, so one place serves every cast with what suits it:
  `"actions": {"solo": [...], "pair": [...], "2girls": [...], "groups": [...]}`. `solo` is
  1girl, 1boy, furry and non-human; `pair` the pairs; `groups` the five groups;
  `people` all of them. A cast gets its own entries and those of these names; `*` serves
  the casts nothing names.
- `"templates": {"name": {...}}` holds what several scenes share; a scene with
  `"use": "name"` (or a list of names) starts from it and adds its own entries. The shipped
  files use it: one template per level, one per place, then a scene per spot.
- Write tags, not sentences: short pieces, no "the", "she", "he", "their".
- `times` lists the hours and skies a scene can have (`"night, rain"`, `"morning, clear sky"`:
  morning, day, afternoon, evening, night; clear, cloudy, overcast, rain, fog, snow). Muse
  draws it first and leaves out the entries of the other lists it contradicts. Leave it out
  for a room with no window.
- Packs made for the first versions of Muse still load, each as a theme of its own.
- The shipped scenes are written by `tools/muse_scenes`: one file per theme or few (places,
  their spots, what people do and wear there). `python3 tools/muse_scenes/build.py` writes
  `data/muse_scenes` again, `lint.py` checks that every entry is tags, not prose.

## Credits

- **TIPO** and **KGen** by KohakuBlueLeaf (<https://github.com/KohakuBlueleaf/KGen>,
  Apache-2.0). The TIPO request format and answer parsing are adapted from KGen; see
  [NOTICE.md](NOTICE.md).
- **WD14 tagger** models by SmilingWolf (<https://huggingface.co/SmilingWolf>).
- **Qwen-VL** by the Qwen team; **llama.cpp** by ggml-org.

Thanks also to **Claude**, for help building this extension.

## License

MIT, see [LICENSE](LICENSE). The parts adapted from KGen stay under Apache-2.0, see
[NOTICE.md](NOTICE.md). The models are not part of this repository: each keeps its own license.
