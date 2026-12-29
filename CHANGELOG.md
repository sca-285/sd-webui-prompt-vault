# Changelog

Prompt Vault follows [semantic versioning](https://semver.org): a new major version may change
the library or saved-prompt files, a minor one adds features, a patch fixes them.
Your data (`prompt_vault/` in the WebUI folder) is never touched by an update.

## Unreleased

### Memory
- Settings → Memory, stop Prompt Vault's models when an image is generated (off by default): the chat model,
  TIPO and WD14 are stopped as txt2img or img2img starts (the API's generations too), for a GPU that cannot
  hold them and the checkpoint at once (#24).

### reForge on Gradio 6
- The Vault tab's button found by its id (`tab_<id>-button`) and in Gradio 6's tab bar
  (`#tabs > .tab-wrapper > [role=tablist]`): its icon and the 🖼️ Send to Vault buttons are back.
- Tabs put on the page only once opened: the Send to Vault button reaches img2img when it first shows; Send to
  Vault waits for the Vault tab's tools to be there.
- 📥 Pull and 📤 Send go through Gradio's own state of the txt2img and img2img prompts, so img2img works before
  its tab has been opened; Muse's and Chat's sends open the tab and wait for its prompt box.
- Freeing VRAM for the vision model knows reForge's ComfyUI memory manager (`comfy.model_management`).
- Gradio 3.41 and 4.40 checked the same way.

### Answers
- 📏 Length beside Verify: one answer from 2K to 32K tokens, or Max (all the context has left); Settings'
  longest answer goes to 32K.
- ⏩ Continue: the last answer carried on in the same message; an answer cut at its length says so.
- ✎ on an answer: changed by hand, read by the model as changed; ↩ Original brings back what it wrote.
- The 🌶️ Spicy preset: the line on minors made absolute, a missing space fixed, line endings made LF.

### Search
- Tavily as a search engine (first in Auto with a key): results with their pages' passages on the question.
- The search plan sees the end of the conversation and today's date: follow-ups searched in full, the year
  added for what changes, a query in the user's language for a local subject.
- Presets: 🌐 Web search (every message searched first, answered with sources), 💬 General assistant,
  🌍 Translator.
- Pictures: 🌐 Web search shows 2 or 3 pictures of the person, place or thing asked about (Tavily, Wikipedia,
  the pages' own pictures, SearXNG), fetched and shrunk here, logos, icons and repeats left out.

### Long files in the chat
- OCR: the scanned pages of a PDF (alone or mixed with text pages) read by the vision model before the
  answer, page by page, stopped and resumed with the next message; then the PDF is not kept, only its text.
- A PDF or text file is kept whole (about 1000 pages, 100 MB): each turn the model reads the pages asked for
  by number and the pages most about the question, with their numbers, instead of the start cut to fit.
- A question about the whole document reads it part by part first and keeps notes on every part, once.
- The page is no longer sent the files' text with every refresh.

### Chat context, its memory and stretching it
- Muse → ⚙: Context up to 128K, the KV cache in f16, q8_0 or q4_0, flash attention (Auto, On, Off; an older
  llama.cpp gets the older -fa by itself), and RoPE (YaRN past what the model was
  trained for, or held to it). The memory the context takes is worked out from the model's file (layers,
  KV heads, Gemma's sliding window, hybrid models) and shown, and Auto placement uses it.
- The window of messages moves in steps and asks llama-server to keep its cache, so a long conversation is
  not read again in full every turn.
- Code: the context in `context.py`, Verify in `verify.py`; Settings → Prompt Vault grouped as Server,
  Model, Memory, Context, Captions, Chat, Verify.

### Chat Verify, looking things up properly
- Search engines one after another (*Auto*): your SearXNG, Brave Search with a free key, DuckDuckGo, then
  DuckDuckGo's lite page when the first asks for a captcha; Wikipedia last. A blocked source is named.
- The top 3 pages are read and their passages on the question kept, instead of one-line snippets.
- Checkpoints and LoRAs looked up on Civitai (kind, base model, trigger words, what the page says).
- A question of fact is searched even when the model plans nothing; the sources win over the draft.
- Settings: Brave Search key, read pages, Civitai.

## 1.1.0 (2026-10-05)

### Qwen Chat
- A Chat tab on Muse's card, and the same conversation in a Qwen Chat window of the Vault tab: a small
  assistant on the Qwen model, answers streamed as they are written, Stop and Again.
- Images (png, jpeg, webp) and text or Markdown files on a message; paste or drop them.
- Presets for the system prompt: Assistant, Tagger, Natural prompt, Video motion (img2vid), Art director, Story &
  roleplay; pick one under Start as or in ⚙, save your own, make one the default for new conversations.
- The Vault tab in two columns: the editor, Workspace (Pull / Send / Clear on one line) and the TIPO / Rewrite /
  Image tabs on the left; Chat and Saved prompts on the right, as tall as the window and following the page. Rewrite
  for the negative prompt too; an emoji picker in the chat (and emoji the model suggests); ⚙ Muse from the Vault's
  chat. One height and spacing for the buttons; the chat's Send in the theme's primary colour.
- Files in the chat: PDF (its text page by page, or a scanned one's pages as images; pypdf is installed for it),
  JSON laid out to be read, and 📎 offers them; attached text is cut to what the model's context holds instead of
  overflowing it.
- Fixed: Gemma, Mistral and GLM called themselves Qwen. The Assistant preset no longer names a model, and a system
  prompt from before ("You are Qwen, …": old conversations, presets you saved, Settings) is told to the model in use
  as itself. Describe's and Rewrite's notes and the server's log name the model in use. A check runs every feature
  that asks the model (chat, Again, Edit, Rewind, Enhance, Write for me, Verify, banned words, thinking, Compact,
  Wrap up, images, Describe, Rewrite) with Gemma, Mistral, GLM and a model for words only.
- ⏪ Rewind on your messages: all after it removed, answered anew. 🗜 Compact: the older part summed up and out of
  the model's memory, kept folded; by itself at 90% of the context. 📝 Wrap up: a write-up of the conversation that
  starts a new one with a clean memory.
- Fixed: Gemma and Mistral refused a conversation where an answer had failed or been removed ("Conversation roles
  must alternate"): your messages in a row are now joined into one turn, for every model. When llama-server cannot
  start, the first line says why (a llama.cpp older than the model, a projector that does not fit, too little VRAM,
  a broken download) and what to do; errors name the model in use, not Qwen.
- Other model families than Qwen: Gemma, Mistral, GLM, Llama, Phi, told from the .gguf itself and named in Muse's
  list and the chat; a vision projector matched by family and size; a model without one runs for words only
  (images refused with a reason); each family's recommended sampling, or your own temperature; llama-server
  started with --jinja (left out for a build that does not know it).
- 🔎 Verify: Qwen drafts, looks the draft up on the web (DuckDuckGo or SearXNG, Wikipedia as a fallback) and its
  tags on Danbooru, then answers corrected, with clickable sources; what was checked is kept under the answer.
- Banned words, for every conversation: a single word blocked while Qwen writes, a phrase asked to be avoided,
  an answer that used one marked ⚠, banned tags left out of the prompts an answer sends on; a list of common
  clichés to start from.
- Fixed: curly quotes, dashes and Vietnamese in answers came out as â€œ, Ã´ (the stream was read as Latin-1).
  Conversations saved with them are repaired when opened or imported.
- ✨ Enhance my draft and ✍ Write for me: Qwen improves what you are writing, or writes your next message from
  the conversation, into the box and not sent; ↩ Undo brings your words back.
- Edit a message of yours (✎ or double-click) and Qwen answers it anew; ↻ Again on any answer. The earlier
  versions are kept, each with the conversation that followed it: ‹ 2/3 › goes back to them.
- The prompt you work on (Muse's idea, the Vault editor, txt2img) read with your message when you choose.
- An answer to the Vault editor, txt2img or Muse's Your prompt in one click (minor-related words left out).
- Conversations live while the WebUI runs; Save keeps one in prompt_vault/chats/, Export gives Markdown
  or JSON, Import brings a JSON one back. A system prompt per conversation; the default in Settings.
- Long conversations keep within the model's context: the oldest messages are left out. A Context meter
  under the box shows how full it is (amber from 75%, red when full); a thinking model's longer answer is
  kept room for; Vietnamese and other accented or non-Latin text is counted closer to its real size.
- Thinking models (Qwen3.5, Qwen3.8…): *Let it think first* in Muse's settings; the reasoning is shown
  apart, live and then folded under the answer, never mixed into it. Off, the model answers at once;
  Describe, Muse and the other prompt tools never let it think.

### Qwen: choose the model on Muse's card
- Muse's settings list the .gguf files in models/VLM (and models/LLM, models/prompt_vault/qwen, a folder of
  your choice): pick the model, and the vision projector beside it (same folder, same size) is picked for
  it; where it lives too. Saved in the WebUI's settings; the server starts again with the new choice.
- A speculative-decoding draft beside a model (dflash-…, …-MTP…, eagle…) is left out of the Model list:
  it only speeds up its model and cannot answer by itself.
- Models on another drive: Qwen's .gguf files in one or more folders of your choice (separated by ;),
  and a folder of your choice for Prompt Vault's own models (WD14, TIPO), from Muse's card or Settings.

### Qwen: VRAM or RAM
- Where Qwen lives: Auto (as many layers on the GPU as fit, less a reserve for Stable Diffusion, the rest
  in RAM; read from the model file), All on GPU, KV cache in RAM, Low VRAM (half the layers or a MoE
  model's experts, the context and the vision part in RAM), RAM only. An older llama.cpp that does not
  know these flags is started without them.

### Muse: every part has something to roll
- Every part of a card now has fifteen and more values to roll through, and a roll never brings back what
  the part has already been until every other one has come: ten rolls, ten different values.
- Wear by kind of place (casual, cozy, formal, business, sporty, beach, outdoor, winter, street, party,
  rustic, bath, fantasy, historical, sci-fi, steampunk, wasteland, nautical, stage, retro, festive,
  school, lingerie), some twenty each for a woman and a man; a job's clothes worn a few ways.
- Doings anyone can have in a place, and doings with what a spot has (sitting at the table, leaning on
  the wall); more teasing, nude and explicit doings, for groups, futanari and non-humans too.
- More shots, angles, viewpoints, light sources (none electric in old worlds), natural light by hour
  and sky, light quality, mood, support and volume, details, styles, expressions (14 per mood), gaze,
  mouth, makeup for men, animals (big ones are never carried, small ones never walked), 30 more jobs.
- A part rolled by hand is drawn even where another part already says something like it.
- Logic: no close-up for two or more people, women's teasing doings for women, poses that need a prop
  only where the prop is, no indoor details under the sea or in an underworld.

### Faster
- An idea takes about 6 ms instead of 15 (the scenes the filters leave are kept between ideas), and the
  scenes are read in the background when the WebUI starts, so the first idea comes at once.

### The Vault tab
- Copy buttons on the Positive and Negative boxes.
- Duplicate tags are dropped when a prompt is sent to txt2img or img2img.
- Fixed: a broken line in the tab's script.

### For contributors
- `tests/run.py` also checks that every part has ten values or more to roll, and that the JavaScript parses.

## 1.0.0 (2026-10-01)

The first release.

### The Vault tab
- An editor for the positive and negative prompt, pulled from and sent to txt2img or img2img.
- A tag library of 2,000+ tags in 20 categories: click to add, right-click to weight,
  Shift+click for the other prompt, search, Hide NSFW; edit it in place, import and export it.
- Suggestions while you type, from the library and about 10,000 Danbooru tags; **Check tags**
  finds typos and made-up tags.
- **Arrange** puts tags in the usual order and drops duplicates (instant, or with Qwen).
- Saved prompts with thumbnails, and the history of your generations.
- Local AI helpers: TIPO (expand a prompt), Qwen-VL (rewrite, describe an image), WD14 (tag an
  image). They run on demand and stop when idle.
- **Image → Prompt** reads an image with WD14, Qwen or both, or takes the prompt saved in it.
- A **Send to Prompt Vault** button under the txt2img and img2img galleries takes the image
  shown there to Image → Prompt.
- The extension has an icon, on its tab and on that button.

### Muse
- A floating button on every tab (`Alt+M`) with prompt ideas, on demand or on a timer.
- 39 themes, about 4,100 scenes: nine places per theme, three spots per place, at four levels
  (SFW, suggestive, nude, explicit; NSFW stays locked until it is turned on). Kitchen, Living
  room, Balcony, Garden, Restroom and School (SFW only) among them.
- Casts from no humans to mixed groups of 6+, futanari, furry, kemono, human + furry, myth and
  fantasy beings, monsters, sci-fi beings and real animals (SFW only); count tags written
  for you.
- Every filter choice leaves 25 scenes or more; what cannot be is greyed out with the reason.
- An idea is a scene in parts (character, face, action, scene, light, camera, look), each
  rolled or locked on its own; the Parts switches turn whole groups off.
- Hour and sky that fit the place; jobs that stay in their worlds; poses that fit the place;
  small parts left out when another part already says the same thing.
- Act and Kink filters for explicit ideas (33 kinks), with anatomy tags that fit the cast.
- Tags, never sentences. NSFW ideas are adults only: every one carries `mature`, and
  minor-related words are dropped from any scene.
- **Your prompt**, two ways: *Keep in front* (what every idea starts with, kept as ideas change)
  or *Build around* (Muse reads your tags into parts, picks a scene that has them and draws
  the rest to fit; 🌱 marks your parts).
- ✕ on a part takes it out of the idea; its + chip brings it back.
- Double-click a part on the card to write it yourself (locked, ✎); double-click a + chip for a
  part the idea left out.
- Tag suggestions while typing in Muse's boxes; optional in the txt2img and img2img prompts.
- Send to txt2img, img2img or the Vault; **Generate** in txt2img or img2img, the image back
  on the card; Arrange, Describe and TIPO on the card; Save; 500 ideas of history.
- A wide two-column card, an avatar of your own, a draggable button.

### For contributors
- `tools/muse_scenes` writes the scene files; `python3 tests/run.py` checks everything, and
  GitHub Actions runs it on every push.
- `python3 tools/package.py` builds the release zip.
