import random as _random
import re


SPECIAL_EMPTY = {"#none", "#пусто"}
SPECIAL_RANDOM = {"#random", "#случайно"}
SPECIAL_LINES = SPECIAL_EMPTY | SPECIAL_RANDOM


class DynamicComboGenerator:
    def __init__(self):
        pass

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "multiline_entries": ("STRING", {
                    "multiline": True,
                    "default": "Option_1\nOption_2\nOption_3",
                    "tooltip": (
                        "One entry per line. Each non-empty line becomes an option in the combo list. "
                        "Special lines (case-insensitive): #None / #Пусто - VALUE returns an empty string; "
                        "#Random / #Случайно - VALUE returns a random line. "
                        "Special lines are never picked by the random choice."
                    ),
                }),
                # Start with a placeholder array; the JS file will dynamically swap these options out
                "selected_value": (["Option_1"], {
                    "tooltip": (
                        "Line returned by VALUE. #None / #Пусто -> empty string; "
                        "#Random / #Случайно -> random line (same as RANDOM_VALUE)."
                    ),
                }),
            },
            "optional": {
                # Seed for RANDOM_VALUE: same seed always picks the same line
                "seed": ("INT", {
                    "default": 0,
                    "min": 0,
                    "max": 0xFFFFFFFF,
                    "control_after_generate": True,
                    "tooltip": (
                        "Seed used to pick the random line (for #Random / #Случайно and RANDOM_VALUE). "
                        "Same seed always picks the same line."
                    ),
                }),
                "clean_pattern": ("STRING", {
                    "default": "",
                    "advanced": True,
                    "tooltip": (
                        "Pattern applied to VALUE/RANDOM_VALUE only (combo list and FULL_TEXT stay intact). "
                        "Empty = no cleaning. Special lines are resolved before cleaning."
                    ),
                }),
                "clean_replace": ("STRING", {
                    "default": "\\1",
                    "advanced": True,
                    "tooltip": "Replacement text. In regex mode use backreferences like \\1, \\2.",
                }),
                "clean_regex": ("BOOLEAN", {
                    "default": False,
                    "advanced": True,
                    "tooltip": "False = plain text match, True = regular expression.",
                }),
                "clean_case_insensitive": ("BOOLEAN", {
                    "default": False,
                    "advanced": True,
                    "tooltip": "Ignore case while matching clean_pattern.",
                }),
            },
        }

    # Outputting wildcard "*" allows the Set/Get system to bypass rigid connection validation
    RETURN_TYPES = ("*", "*", "*")
    RETURN_NAMES = ("VALUE", "RANDOM_VALUE", "FULL_TEXT")
    FUNCTION = "process_combo"
    CATEGORY = "CustomRouting"

    @staticmethod
    def _clean(text, pattern, replace, use_regex, case_insensitive):
        if not pattern:
            return text
        flags = re.IGNORECASE if case_insensitive else 0
        if use_regex:
            try:
                return re.sub(pattern, replace, text, flags=flags)
            except re.error:
                return text
        return re.sub(re.escape(pattern), lambda _: replace, text, flags=flags)

    def process_combo(self, multiline_entries, selected_value, seed=0,
                      clean_pattern="", clean_replace="\\1", clean_regex=False, clean_case_insensitive=False):
        lines = [line.strip() for line in str(multiline_entries).split("\n") if line.strip()]
        # Special lines must never be picked by the random choice
        pool = [line for line in lines if line.lower() not in SPECIAL_LINES]
        random_line = pool[_random.Random(seed).randrange(len(pool))] if pool else ""

        selected = str(selected_value)
        selected_lower = selected.strip().lower()
        if selected_lower in SPECIAL_EMPTY:
            value = ""
        elif selected_lower in SPECIAL_RANDOM:
            value = random_line
        else:
            # Fallback security: return whatever value is currently written/selected
            value = selected

        value = self._clean(value, clean_pattern, clean_replace, clean_regex, clean_case_insensitive)
        random_value = self._clean(random_line, clean_pattern, clean_replace, clean_regex, clean_case_insensitive)
        return (value, random_value, str(multiline_entries))

    @classmethod
    def VALIDATE_INPUTS(cls, **kwargs):
        # Overriding this native method forces ComfyUI's backend executor to bypass
        # the rule checking if 'selected_value' exists in the original static ["Option_1"] array.
        return True

NODE_CLASS_MAPPINGS = {
    "DynamicComboGenerator": DynamicComboGenerator
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "DynamicComboGenerator": "Dynamic Text-to-Combo"
}
