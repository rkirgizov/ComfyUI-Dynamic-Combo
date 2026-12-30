import random as _random


class DynamicComboGenerator:
    def __init__(self):
        pass

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "multiline_entries": ("STRING", {"multiline": True, "default": "Option_1\nOption_2\nOption_3"}),
                # Start with a placeholder array; the JS file will dynamically swap these options out
                "selected_value": (["Option_1"], {}),
                # When enabled, VALUE also returns the random line instead of the selected one
                "random": ("BOOLEAN", {"default": False}),
            },
            "optional": {
                # Seed for RANDOM_VALUE: same seed always picks the same line
                "seed": ("INT", {"default": 0, "min": 0, "max": 0xFFFFFFFF, "control_after_generate": True}),
            },
        }

    # Outputting wildcard "*" allows the Set/Get system to bypass rigid connection validation
    RETURN_TYPES = ("*", "*", "*")
    RETURN_NAMES = ("VALUE", "RANDOM_VALUE", "FULL_TEXT")
    FUNCTION = "process_combo"
    CATEGORY = "CustomRouting"

    def process_combo(self, multiline_entries, selected_value, seed=0, random=False):
        lines = [line.strip() for line in str(multiline_entries).split("\n") if line.strip()]
        random_value = lines[_random.Random(seed).randrange(len(lines))] if lines else ""
        # Fallback security: return whatever value is currently written/selected
        value = random_value if random else str(selected_value)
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
