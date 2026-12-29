"""Prompt Vault: registers the tab, its settings and the routes its page talks to."""

import os
import sys
import threading

from modules import script_callbacks

# lib_vault sits next to scripts/. The WebUI puts the extension on sys.path only while it
# loads this file; the tab's callbacks run long after, so pin it.
EXTENSION_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if EXTENSION_ROOT not in sys.path:
    sys.path.insert(0, EXTENSION_ROOT)

from lib_vault import TAG, api, settings, ui  # noqa: E402

_routes_added = set()


def on_ui_tabs():
    return [(ui.build(), "Prompt Vault", "prompt_vault_tab")]


def on_app_started(_demo, app):
    if id(app) in _routes_added:
        return
    _routes_added.add(id(app))
    try:
        from lib_vault import llama

        llama.reap_leftovers()
    except Exception:
        pass
    try:
        api.register(app)
    except Exception as exc:
        print(f"{TAG} the library routes could not be added: {exc}")

    def warm():  # Muse's scenes, read while the page loads: the first idea comes at once
        try:
            from lib_vault import muse

            muse.catalogue()
        except Exception as exc:
            print(f"{TAG} Muse could not read its scenes yet: {exc}")

    threading.Thread(target=warm, name="prompt-vault-warm", daemon=True).start()


try:
    from modules import scripts as _scripts
except Exception:  # not in a WebUI (the tests)
    _scripts = None

if _scripts is not None:
    class PromptVaultFreeOnGenerate(_scripts.Script):
        """Settings → Prompt Vault → Memory: stop the chat model, TIPO and WD14 as an image is generated.
        No controls of its own; it runs for every generation, the API's too."""

        def title(self):
            return "Prompt Vault: free its models on Generate"

        def show(self, is_img2img):
            return _scripts.AlwaysVisible

        def ui(self, is_img2img):
            return []

        def _free(self, p):
            if getattr(p, "_pv_freed", False):
                return
            try:
                p._pv_freed = True
            except Exception:
                pass
            try:
                from lib_vault import llama

                llama.free_for_generation()
            except Exception as exc:
                print(f"{TAG} could not stop its models before the generation: {exc}")

        def before_process(self, p, *args):  # A1111 1.6+, Forge, reForge
            self._free(p)

        def process(self, p, *args):  # older WebUIs without before_process
            self._free(p)


script_callbacks.on_after_component(ui.remember_component)
script_callbacks.on_ui_tabs(on_ui_tabs)
script_callbacks.on_ui_settings(settings.register)
script_callbacks.on_app_started(on_app_started)
