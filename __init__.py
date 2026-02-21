import json
from aqt.qt import QAction
from aqt.utils import showInfo
from aqt.editor import Editor
from aqt.gui_hooks import editor_did_init_buttons
import os

addon_dir = os.path.dirname(__file__)

with open(os.path.join(addon_dir, "dictionary.json"), "r", encoding="utf-8") as f:
  word_dict = json.load(f)

with open(os.path.join(addon_dir, "config.json"), "r", encoding="utf-8") as f:
  config = json.load(f)

field_mapping = config.get("field_mapping")


def fill_definition(editor: Editor):
  note_type_name = editor.note.model()['name']
  mapping = field_mapping.get(note_type_name)

  if not mapping:
    showInfo(f"No mapping for {note_type_name}")
    return
  
  keyword_index = mapping["keyword"]
  definition_index = mapping["definition"]

  word = editor.note.fields[keyword_index].strip()
  if not word:
    showInfo("Word is empty!")
    return
  
  meaning = word_dict.get(word)
  if isinstance(meaning, list):
    meaning = "<br>".join([str(m).strip() for m in meaning])
  if not meaning:
    showInfo(f"{word} not found in dictionary!")

  editor.note.fields[definition_index] = meaning
  editor.loadNote()

def add_lookup_button(buttons, editor):
    action = editor.addButton(
        "",
        "lookupGCIDE",
        lambda e=editor: fill_definition(e),
        tip="Lookup GCIDE"
    )

    buttons.append(action)
    return buttons

editor_did_init_buttons.append(add_lookup_button)