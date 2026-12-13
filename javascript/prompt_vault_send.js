// Prompt Vault: its icon on its tab, and a button under the txt2img and img2img galleries that
// takes the image shown there to the Vault tab's Image → Prompt.

(() => {
    'use strict';

    const ICON = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" aria-hidden="true">'
        + '<defs><linearGradient id="pv-icon-bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffb43a"/>'
        + '<stop offset="1" stop-color="#ea580c"/></linearGradient></defs>'
        + '<rect x="2" y="2" width="60" height="60" rx="14" fill="url(#pv-icon-bg)"/>'
        + '<rect x="9" y="14" width="42" height="42" rx="9" fill="none" stroke="#fff" stroke-width="4"/>'
        + '<rect x="6" y="21" width="5" height="7" rx="2" fill="#fff"/><rect x="6" y="42" width="5" height="7" rx="2" fill="#fff"/>'
        + '<circle cx="30" cy="35" r="11" fill="none" stroke="#fff" stroke-width="3"/>'
        + '<g stroke="#fff" stroke-width="3" stroke-linecap="round"><line x1="30" y1="35" x2="30" y2="21"/>'
        + '<line x1="30" y1="35" x2="42.1" y2="42"/><line x1="30" y1="35" x2="17.9" y2="42"/></g>'
        + '<g fill="#fff"><circle cx="30" cy="21" r="2.6"/><circle cx="42.1" cy="42" r="2.6"/><circle cx="17.9" cy="42" r="2.6"/>'
        + '<circle cx="30" cy="35" r="4"/></g>'
        + '<path d="M51 3 L53.4 9.6 L60 12 L53.4 14.4 L51 21 L48.6 14.4 L42 12 L48.6 9.6 Z" fill="#fff" stroke="#ea580c" '
        + 'stroke-width="1.5" stroke-linejoin="round"/></svg>';

    const app = () => (typeof gradioApp === 'function' ? gradioApp() : document);
    const $ = (sel, root) => (root || app()).querySelector(sel);
    const wait = (ms) => new Promise((r) => setTimeout(r, ms));

    // an element that may not be on the page yet, waited for a few seconds
    async function until(selector, ms = 6000) {
        const pv = window.promptVault;
        if (pv && pv.mounted) return pv.mounted(selector, ms);
        for (let t = 0; t < ms; t += 100) { const n = $(selector); if (n) return n; await wait(100); }
        return $(selector);
    }

    function icon(cls) {
        const span = document.createElement('span');
        span.className = cls;
        span.innerHTML = ICON;
        return span;
    }

    function toast(message, bad) {
        const box = $('#pv_toast') || (document.querySelector('.gradio-container') || document.body).appendChild(Object.assign(document.createElement('div'), {id: 'pv_toast'}));
        box.textContent = message;
        box.className = 'pv-show' + (bad ? ' pv-bad' : '');
        clearTimeout(toast.t);
        toast.t = setTimeout(() => { box.className = ''; }, bad ? 5000 : 2200);
    }

    const TAB_ID = 'prompt_vault_tab';
    const TAB_NAME = 'Prompt Vault';

    // the Vault tab's button: by its id (Gradio 4 and 6: tab_<id>-button), by the panel it controls, or by
    // its name in the tab bar (Gradio 3: #tabs > .tab-nav, Gradio 6: #tabs > .tab-wrapper > [role=tablist])
    function vaultTabButton() {
        const pv = window.promptVault;
        if (pv && pv.tabButton) return pv.tabButton(TAB_ID, TAB_NAME);
        return $(`#tab_${TAB_ID}-button`) || $(`button[aria-controls="tab_${TAB_ID}"]`)
            || [...app().querySelectorAll('#tabs > .tab-nav button, #tabs > div > button, #tabs > .tab-wrapper [role=tablist] button, #tabs [role=tab]')]
                .find((b) => b.textContent.trim().replace(/\s+/g, ' ').endsWith(TAB_NAME));
    }

    // style.css draws the icon on a button it can find by id or by aria-controls (Gradio 4 and 6); a
    // button with neither (Gradio 3) gets it here, again whenever the tab bar is redrawn
    const cssDrawsIcon = (b) => b.id === `tab_${TAB_ID}-button` || b.getAttribute('aria-controls') === `tab_${TAB_ID}`;
    function putIcon() {
        const b = vaultTabButton();
        if (b && !cssDrawsIcon(b) && !b.querySelector('.pv-tab-icon')) b.prepend(icon('pv-tab-icon'));
        return b;
    }
    function tabIcon() {
        const b = putIcon();
        if (!b || tabIcon.watching) return;
        const bar = $('#tabs > .tab-nav') || $('#tabs > .tab-wrapper') || b.parentElement;
        if (!bar) return;
        tabIcon.watching = true;
        new MutationObserver(putIcon).observe(bar, {childList: true, subtree: true});
    }

    // the image the gallery shows: the one picked, or the first
    function shownImage(tab) {
        const gallery = $(`#${tab}_gallery`);
        if (!gallery) return '';
        const thumbs = [...gallery.querySelectorAll('.thumbnail-item img, .thumbnails img')];
        let i = -1;
        try { if (typeof selected_gallery_index === 'function') i = selected_gallery_index(); } catch (e) { /* not that gallery */ }
        if (thumbs[i]) return thumbs[i].src;
        const preview = gallery.querySelector('.preview img, button.image-button img, img');
        return (preview && preview.src) || (thumbs[0] && thumbs[0].src) || '';
    }

    async function sendToVault(tab) {
        const src = shownImage(tab);
        if (!src) { toast('No image in ' + tab + ' yet', true); return; }
        let file;
        try {
            const blob = await (await fetch(src)).blob();
            file = new File([blob], 'image.png', {type: blob.type || 'image/png'});
        } catch (e) { toast('Could not read the image: ' + e.message, true); return; }
        const tabButton = vaultTabButton();
        if (!tabButton) { toast('The Prompt Vault tab is not on the page', true); return; }
        tabButton.click();
        // Gradio 6 puts the tab's content on the page the first time it is opened: wait for it
        const rail = await until('#pv_tool_rail');
        const imageOpt = rail && [...rail.querySelectorAll('label, input, button')].find((n) =>
            (n.value === 'Image') || ((n.textContent || '').trim() === 'Image'));
        if (imageOpt) { imageOpt.click(); await wait(250); }
        const pane = await until('#pv_image');
        if (!pane) { toast('Image → Prompt is not ready: open it once and try again', true); return; }
        const clear = $('#pv_image_input button[aria-label="Clear"], #pv_image_input button[title="Clear"]');
        if (clear) { clear.click(); await wait(250); }
        const input = await until('#pv_image_input input[type="file"]', 3000);
        if (!input) { toast('Image → Prompt is not ready: open it once and try again', true); return; }
        const dt = new DataTransfer();
        dt.items.add(file);
        input.files = dt.files;
        input.dispatchEvent(new Event('change', {bubbles: true}));
        pane.scrollIntoView({behavior: 'smooth', block: 'start'});
        toast('In Image → Prompt: read it, or use the prompt saved in it');
    }

    // next to the WebUI's own "send to" buttons, the same kind of button
    function sendButtons() {
        for (const tab of ['txt2img', 'img2img']) {
            const row = $(`#image_buttons_${tab}`);
            // Gradio 6 puts the row on the page before its buttons: wait for them
            if (!row || !row.firstElementChild || $(`#${tab}_send_to_prompt_vault`)) continue;
            const like = $(`#${tab}_send_to_extras`) || row.querySelector('button');
            const b = document.createElement('button');
            b.id = `${tab}_send_to_prompt_vault`;
            b.type = 'button';
            b.className = (like ? like.className : 'lg secondary tool') + ' pv-send-vault';
            b.title = 'Send the image to Prompt Vault: Image → Prompt';
            b.setAttribute('aria-label', b.title);
            b.append(icon('pv-send-icon'));
            b.addEventListener('click', () => sendToVault(tab));
            (like && like.parentElement === row ? like : row.lastElementChild).after(b);
        }
    }

    // txt2img's and img2img's buttons: on Gradio 6 img2img is put on the page the first time it is opened,
    // so the button is added whenever a gallery's buttons show up, not only once at load
    let watching = false;
    function watchMounts() {
        if (watching) return;
        watching = true;
        if (typeof onElementMounted === 'function') {
            onElementMounted('#image_buttons_txt2img, #image_buttons_img2img', sendButtons);
            onElementMounted(`#tab_${TAB_ID}-button, button[aria-controls="tab_${TAB_ID}"]`, tabIcon);
        }
        if (typeof onUiTabChange === 'function') onUiTabChange(() => { tabIcon(); sendButtons(); });
        if (typeof onAfterUiUpdate === 'function') onAfterUiUpdate(() => { if (!$('#img2img_send_to_prompt_vault')) sendButtons(); });
    }

    const boot = (tries = 0) => {
        tabIcon();
        sendButtons();
        watchMounts();
        if ((!vaultTabButton() || !$('#image_buttons_txt2img')) && tries < 40) setTimeout(() => boot(tries + 1), 800);
    };
    if (typeof onUiLoaded === 'function') onUiLoaded(boot);
    else document.addEventListener('DOMContentLoaded', () => setTimeout(boot, 1000));
})();
