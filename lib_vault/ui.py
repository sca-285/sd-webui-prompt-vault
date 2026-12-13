"""The Prompt Vault tab.

Button emojis avoid the ones Lobe Theme swaps for icons (✨ 🪄 🖼️ 💾 ⬇️ 📋 🔄 ⇅ ...): it replaces
the whole label of any button that contains one.

Top to bottom: the editor (positive and negative), the AI tools (TIPO, Qwen,
Image -> Prompt), saved prompts and history, and the tag library. The library,
saved prompts and history are drawn by javascript/prompt_vault.js from the
routes in api.py; Gradio only holds the editor and the AI tools.
"""

from __future__ import annotations

import base64
import io

import gradio as gr

from . import VERSION, qwen, qwen_prompts, store, text, tipo, wd14
from . import llama

INTO = ["Replace", "Append"]
READ_WITH = ["WD14 tags", "Model tags", "Model description", "WD14 tags + model description"]

# The prompt boxes of txt2img and img2img, kept as the WebUI makes them (on_after_component), so Pull
# and Send work through Gradio's own state. On Gradio 6 a tab is only put on the page once it is
# opened, so a box of img2img may not be there for the page's script to read or write.
PROMPT_BOXES = ("txt2img_prompt", "txt2img_neg_prompt", "img2img_prompt", "img2img_neg_prompt")
_boxes = {}


def remember_component(component, **kwargs):
    elem_id = kwargs.get("elem_id") or getattr(component, "elem_id", None)
    if elem_id in PROMPT_BOXES and elem_id not in _boxes:
        _boxes[elem_id] = component


def _prompt_boxes():
    return [_boxes[i] for i in PROMPT_BOXES] if all(i in _boxes for i in PROMPT_BOXES) else None


# what the page shows in a box, read where the box is on the page; null where it is not (Gradio 6,
# a tab not opened yet), then the box's value in Gradio's state is used
JS_PULL = """
function(target, pos, neg, ...boxes) {
    const get = (id) => { const el = gradioApp().querySelector('#' + id + ' textarea'); return el ? el.value : null; };
    return [target, get(target + '_prompt'), get(target + '_neg_prompt'), ...boxes];
}
"""

# Pull without the boxes in hand: only what is on the page
JS_PULL_PAGE = """
function(target, pos, neg) {
    const get = (id) => { const el = gradioApp().querySelector('#' + id + ' textarea'); return el ? el.value : null; };
    const p = get(target + '_prompt'), n = get(target + '_neg_prompt');
    return [target, p === null ? pos : p, n === null ? neg : n];
}
"""

JS_CLEAN = """
function(target, pos, neg) {
    const clean = (value) => (window.promptVault && promptVault.dedupePrompt) ? promptVault.dedupePrompt(value || '') : (value || '');
    return [target, clean(pos), clean(neg)];
}
"""

# Send without the boxes in hand (they were not seen being made): written on the page, as before
JS_SEND = """
function(target, pos, neg) {
    const clean = (value) => (window.promptVault && promptVault.dedupePrompt) ? promptVault.dedupePrompt(value || '') : (value || '');
    const put = (id, value) => {
        const el = gradioApp().querySelector('#' + id + ' textarea');
        if (!el || !value.trim()) return;
        el.value = value;
        if (typeof updateInput === 'function') updateInput(el); else el.dispatchEvent(new Event('input', {bubbles: true}));
    };
    pos = clean(pos);
    neg = clean(neg);
    put(target + '_prompt', pos);
    put(target + '_neg_prompt', neg);
    return [target, pos, neg];
}
"""


def pull_from(target, page_pos, page_neg, t2i_pos, t2i_neg, i2i_pos, i2i_neg):
    state_pos, state_neg = (i2i_pos, i2i_neg) if target == "img2img" else (t2i_pos, t2i_neg)
    pos = page_pos if page_pos is not None else state_pos
    neg = page_neg if page_neg is not None else state_neg
    return pos or "", neg or ""


def send_to(target, pos, neg):
    """The editor into the chosen tab's boxes; an empty one leaves that box as it is."""
    keep = gr.update()
    pos_out = gr.update(value=pos) if (pos or "").strip() else keep
    neg_out = gr.update(value=neg) if (neg or "").strip() else keep
    if target == "img2img":
        return pos, neg, keep, keep, pos_out, neg_out
    return pos, neg, pos_out, neg_out, keep, keep


JS_RELOAD_SAVED = "function(){ if (window.promptVault) window.promptVault.reloadSaved(); return []; }"


def _note(message):
    return f"<span class='pv-note'>{message}</span>" if message else ""


def _thumb(image):
    if image is None:
        return None
    try:
        im = image.convert("RGB")
        im.thumbnail((160, 160))
        buf = io.BytesIO()
        im.save(buf, format="JPEG", quality=80)
        return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode("ascii")
    except Exception:
        return None


def _generation_info(image):
    """The positive and negative prompt written into an image by the WebUI, or None."""
    if image is None:
        return None
    info = (getattr(image, "info", None) or {}).get("parameters")
    if not info:
        try:
            from modules import images

            info, _ = images.read_info_from_image(image)
        except Exception:
            info = None
    if not info:
        return None
    parse = None
    for path in ("modules.infotext_utils", "modules.generation_parameters_copypaste"):
        try:
            parse = __import__(path, fromlist=["parse_generation_parameters"]).parse_generation_parameters
            break
        except Exception:
            continue
    if parse is None:
        return None
    try:
        params = parse(info)
    except Exception:
        return None
    return params.get("Prompt", ""), params.get("Negative prompt", "")


def _copyable(**kwargs):
    """A text box with Gradio's own copy button, where this Gradio has it."""
    try:
        return gr.Textbox(show_copy_button=True, **kwargs)
    except TypeError:
        return gr.Textbox(**kwargs)


def build():
    with gr.Blocks(analytics_enabled=False) as tab:
        with gr.Row(elem_id="pv_top"):
            with gr.Column(scale=3, elem_id="pv_editor_col"):
                with gr.Group(elem_id="pv_editor"):
                    positive = _copyable(label="Positive", lines=4, elem_id="pv_positive",
                                         placeholder="Type, pick tags from the library below, or pull from txt2img")
                    negative = _copyable(label="Negative", lines=2, elem_id="pv_negative",
                                         placeholder="Negative prompt; tags of the Negative categories land here")
                gr.HTML("<div id='pv_editor_tools'></div>")
                with gr.Row(elem_id="pv_io_row"):
                    target = gr.Radio(["txt2img", "img2img"], value="txt2img", label="Workspace",
                                      elem_id="pv_target", scale=0, min_width=220)
                    pull = gr.Button("📥 Pull", elem_id="pv_pull", scale=0, min_width=0)
                    send = gr.Button("📤 Send", variant="primary", elem_id="pv_send", scale=0, min_width=0)
                    clear = gr.Button("🧹 Clear", elem_id="pv_clear", scale=0, min_width=0)
                with gr.Column(elem_id="pv_tools"):
                    tool = gr.Radio(["TIPO", "Rewrite", "Image"], value="TIPO", show_label=False,
                                    elem_id="pv_tool_rail")
                    with gr.Column(elem_id="pv_tool_pane"):
                        with gr.Group(visible=True, elem_id="pv_tipo") as tipo_pane:
                            gr.Markdown("Turns a few tags or a short idea into a full prompt. Runs on this machine; the model "
                                        "(0.4-2 GB) downloads on first use. Settings → **Prompt Vault (TIPO)**.",
                                        elem_classes=["pv-help"])
                            tipo_output = gr.Radio(tipo.OUTPUTS, value="Tags + natural language", label="Output",
                                                   elem_id="pv_tipo_output")
                            tipo_length = gr.Radio(tipo.LENGTHS, value="long", label="Length", elem_id="pv_tipo_length")
                            tipo_ban = gr.Textbox(label="Never add", placeholder="e.g. text, watermark, *hat (wildcards work)",
                                                  lines=1, elem_id="pv_tipo_ban")
                            with gr.Row():
                                tipo_seed = gr.Number(value=-1, precision=0, label="Seed (-1: random)", elem_id="pv_tipo_seed")
                                tipo_temp = gr.Slider(0.1, 1.5, value=0.35, step=0.05, label="Temperature",
                                                      elem_id="pv_tipo_temp")
                            tipo_into = gr.Radio(INTO, value="Replace", label="Into the editor", elem_id="pv_tipo_into",
                                                 info="TIPO keeps your own tags, so Replace does not lose anything")
                            tipo_btn = gr.Button("🌱 Expand the positive prompt", variant="primary", elem_id="pv_tipo_run")
                            tipo_note = gr.HTML("", elem_id="pv_tipo_note")

                        with gr.Group(visible=False, elem_id="pv_qwen") as qwen_pane:
                            gr.Markdown("Your chat & vision model (Qwen, Gemma, Mistral, GLM…, chosen in Muse → ⚙) rewrites "
                                        "the positive or the negative prompt.", elem_classes=["pv-help"])
                            qwen_task = gr.Radio(list(qwen_prompts.TEXT_TASKS), value="Tags → sentence", label="Task",
                                                 elem_id="pv_qwen_task")
                            qwen_instruction = gr.Textbox(label="Instruction", lines=1, visible=False, elem_id="pv_qwen_instruction",
                                                          placeholder="e.g. make it night time, keep the character")
                            qwen_into = gr.Radio(INTO, value="Replace", label="Into the editor", elem_id="pv_qwen_into")
                            with gr.Row():
                                qwen_btn = gr.Button("✍️ Rewrite the positive prompt", variant="primary", elem_id="pv_qwen_run")
                                qwen_neg_btn = gr.Button("✍️ Rewrite the negative prompt", elem_id="pv_qwen_neg")
                            qwen_note = gr.HTML("", elem_id="pv_qwen_note")

                        with gr.Group(visible=False, elem_id="pv_image") as image_pane:
                            gr.Markdown("WD14 gives exact Danbooru tags (anime, illustration; CPU, no VRAM). The model (one with vision) describes "
                                        "any image in words, photos too. Both together: WD14's tags steer its description.",
                                        elem_classes=["pv-help"])
                            image = gr.Image(label="Image", type="pil", height=300, elem_id="pv_image_input")
                            read_with = gr.Radio(READ_WITH, value="WD14 tags", label="Read with", elem_id="pv_read_with")
                            with gr.Column():
                                wd_general = gr.Slider(0.1, 0.95, value=0.35, step=0.01, label="WD14 tag threshold",
                                                       elem_id="pv_wd_general")
                                wd_character = gr.Slider(0.1, 0.99, value=0.85, step=0.01, label="WD14 character threshold",
                                                         elem_id="pv_wd_character")
                            wd_rating = gr.Checkbox(False, label="Add the rating tag (general, sensitive...)", elem_id="pv_wd_rating")
                            image_into = gr.Radio(INTO, value="Replace", label="Into the editor", elem_id="pv_image_into")
                            read_btn = gr.Button("🔎 Read the image", variant="primary", elem_id="pv_read")
                            info_btn = gr.Button("🧾 Use the prompt saved in the image", elem_id="pv_png_info")
                            image_note = gr.HTML("", elem_id="pv_image_note")

            with gr.Column(scale=2, elem_id="pv_side"):
                with gr.Tabs(elem_id="pv_side_tabs"):
                    with gr.Tab("💬 Chat"):
                        gr.HTML("<div id='pv_chat_vault' class='pv-chat-host'></div>")
                    with gr.Tab("📚 Saved"):
                        with gr.Row(equal_height=True):
                            save_name = gr.Textbox(label="Name", lines=1, scale=3, elem_id="pv_save_name",
                                                   placeholder="Saving under an existing name updates it")
                            save_btn = gr.Button("📌 Save the editor", variant="primary", scale=1, elem_id="pv_save")
                        save_note = gr.HTML("")
                        gr.HTML("<div id='pv_saved'></div>")

        # ============================================================ library
        gr.HTML("<div id='pv_library'><div class='pv-loading'>Loading the library…</div></div>")

        with gr.Row(elem_id="pv_ai_row"):
            status_btn = gr.Button("ℹ️ AI model status", elem_id="pv_ai_status")
            stop_btn = gr.Button("⏹️ Stop all AI models", elem_id="pv_ai_stop")
        ai_note = gr.HTML("")
        gr.HTML(f"<div class='pv-version'>Prompt Vault {VERSION} · "
                "<a href='https://github.com/sca-285/sd-webui-prompt-vault/blob/main/CHANGELOG.md' target='_blank'>"
                "what's new</a></div>")

        # ============================================================ logic
        def run_tipo(pos, output, length, ban, seed, temp, into):
            result, note = tipo.expand(pos, output, length, ban, seed, temp)
            return (text.merge(pos, result, into) if result else pos), _note(note)

        def run_qwen(pos, task, instruction, into):
            result, note = qwen.rewrite(pos, task, instruction)
            return (text.merge(pos, result, into) if result else pos), _note(note)

        def run_qwen_neg(neg, task, instruction, into):
            result, note = qwen.rewrite(neg, task, instruction)
            return (text.merge(neg, result, into) if result else neg), _note(note)

        def show_tool(name):
            return (gr.update(visible=name == "TIPO"),
                    gr.update(visible=name == "Rewrite"),
                    gr.update(visible=name == "Image"))

        def run_read(img, how, general, character, rating, pos, into):
            if img is None:
                return pos, _note("Load an image first.")
            notes, result = [], ""
            tags = ""
            if how.startswith("WD14"):
                tags, note, scored = wd14.tag(img, general, character, rating)
                notes.append(note)
                if scored:
                    top = ", ".join(f"{t} {p:.0%}" for t, p in scored[:8])
                    notes.append(f"<span class='pv-scores'>{top}{' …' if len(scored) > 8 else ''}</span>")
                result = tags
            if how == "Model tags":
                result, note = qwen.read_image(img, "tags")
                notes.append(note)
            elif "description" in how:
                desc, note = qwen.read_image(img, "description", hint_tags=tags)
                notes.append(note)
                result = f"{tags}, {desc}" if tags and desc else (desc or tags)
            return (text.merge(pos, result, into) if result else pos), _note("<br>".join(n for n in notes if n))

        def use_info(img):
            found = _generation_info(img)
            if not found:
                return gr.update(), gr.update(), _note("This image carries no generation info.")
            return found[0], found[1], _note("Prompt taken from the image's generation info.")

        def image_changed(img):
            if img is not None and _generation_info(img):
                return _note("This image carries its prompt: 🧾 puts it in the editor.")
            return ""

        def save_prompt(name, pos, neg, img):
            try:
                entry = store.save_prompt(name, pos, neg, _thumb(img))
                return _note(f"Saved as “{entry['name']}”."), ""
            except store.VaultError as exc:
                return _note(str(exc)), gr.update()

        def stop_all():
            stopped = llama.stop_all()
            if wd14.unload():
                stopped.append("WD14")
            return _note(("Stopped: " + ", ".join(stopped)) if stopped else "Nothing was running.")

        def status():
            lines = llama.status_all().split("\n")
            lines.append("WD14: loaded" if wd14._state["session"] is not None else "WD14: not loaded")
            return _note("<br>".join(lines))

        boxes = _prompt_boxes()
        if boxes:
            pull.click(pull_from, _js=JS_PULL, inputs=[target, positive, negative] + boxes,
                       outputs=[positive, negative])
            send.click(send_to, _js=JS_CLEAN, inputs=[target, positive, negative],
                       outputs=[positive, negative] + boxes)
        else:
            pull.click(None, _js=JS_PULL_PAGE, inputs=[target, positive, negative], outputs=[target, positive, negative])
            send.click(None, _js=JS_SEND, inputs=[target, positive, negative], outputs=[target, positive, negative])
        clear.click(lambda: ("", ""), outputs=[positive, negative])

        tool.change(show_tool, inputs=[tool], outputs=[tipo_pane, qwen_pane, image_pane])
        tipo_btn.click(run_tipo, inputs=[positive, tipo_output, tipo_length, tipo_ban, tipo_seed, tipo_temp,
                                         tipo_into], outputs=[positive, tipo_note])
        qwen_task.change(lambda t: gr.update(visible=t == "Follow my instruction"), inputs=[qwen_task],
                         outputs=[qwen_instruction])
        qwen_btn.click(run_qwen, inputs=[positive, qwen_task, qwen_instruction, qwen_into],
                       outputs=[positive, qwen_note])
        qwen_neg_btn.click(run_qwen_neg, inputs=[negative, qwen_task, qwen_instruction, qwen_into],
                           outputs=[negative, qwen_note])
        read_btn.click(run_read, inputs=[image, read_with, wd_general, wd_character, wd_rating, positive, image_into],
                       outputs=[positive, image_note])
        info_btn.click(use_info, inputs=[image], outputs=[positive, negative, image_note])
        image.change(image_changed, inputs=[image], outputs=[image_note])
        save_btn.click(save_prompt, inputs=[save_name, positive, negative, image], outputs=[save_note, save_name]) \
            .then(None, _js=JS_RELOAD_SAVED)
        status_btn.click(status, outputs=[ai_note])
        stop_btn.click(stop_all, outputs=[ai_note])

    return tab
