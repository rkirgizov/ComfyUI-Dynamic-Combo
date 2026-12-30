# ComfyUI Dynamic Text-to-Combo Generator

A utility custom node for ComfyUI that dynamically populates a dropdown selection field from a multiline text field input. It provides a selected value, a seed-controlled random value, the full source text, and optional search & replace cleaning of the outputs. Outputs are configured as a wildcard type (`*`), allowing it to route custom values into standard Variable Set/Get nodes and control strict combo inputs on downstream destination nodes.

## Features
* **Dynamic Generation:** Type entries into the text area line-by-line; the dropdown field updates in real-time on the UI frontend.
* **Three Outputs:** `VALUE` (selected line), `RANDOM_VALUE` (random line, controlled by `seed`) and `FULL_TEXT` (the entire text field as-is).
* **Special Lines:** `#None` / `#Пусто` make `VALUE` return an empty string; `#Random` / `#Случайно` make `VALUE` return a random line. Special lines are never picked by the random choice.
* **Seed with Randomizer:** `seed` is a standard ComfyUI INT widget with the built-in `control_after_generate` menu (Fixed / Increment / Decrement / Randomize), so the random line can change on every run or stay reproducible.
* **Output Cleaning (Advanced):** Optional regex/plain-text search & replace applied only to `VALUE` and `RANDOM_VALUE` — the combo list and `FULL_TEXT` always keep the original lines.
* **Variable Routing Compatibility:** Outputs a wildcard type (`*`) to completely bypass ComfyUI's standard connection validation checks.
* **Smart Backend Fallbacks:** Implements custom input validation bypasses preventing execution loops from crashing if active choices are modified mid-run.

## Inputs

| Input | Type | Description |
|---|---|---|
| `multiline_entries` | STRING (multiline) | One option per line; empty lines are ignored. |
| `selected_value` | COMBO | The active line returned by `VALUE`. |
| `seed` | INT (optional) | Seed for the random line; same seed always picks the same line. Has the `control_after_generate` menu. |
| `clean_pattern` | STRING (advanced) | Search pattern. Empty = cleaning disabled. |
| `clean_replace` | STRING (advanced) | Replacement text; in regex mode supports backreferences like `\1`. |
| `clean_regex` | BOOLEAN (advanced) | `False` = plain text match, `True` = regular expression. |
| `clean_case_insensitive` | BOOLEAN (advanced) | Ignore case while matching `clean_pattern`. |

## Outputs

| Output | Description |
|---|---|
| `VALUE` | Selected line, or `""` for `#None` / `#Пусто`, or a random line for `#Random` / `#Случайно`. Cleaned if `clean_pattern` is set. |
| `RANDOM_VALUE` | Random line from the non-special entries, picked using `seed`. Cleaned if `clean_pattern` is set. |
| `FULL_TEXT` | The raw content of `multiline_entries`, never cleaned. |

## Special Lines
Add these lines to `multiline_entries` and select them in the combo to change what `VALUE` returns (case-insensitive, the leading `#` is required):

* `#None` or `#Пусто` — `VALUE` returns an empty string.
* `#Random` or `#Случайно` — `VALUE` returns the same random line as `RANDOM_VALUE`.

Special lines are excluded from the random pool, so `#Random` / `RANDOM_VALUE` never resolves to `#None` or `#Random`.

## Cleaning (Advanced Inputs)
The cleaning block appears under **Show advanced inputs** on the node. It performs a search & replace on `VALUE` and `RANDOM_VALUE` only, which lets you strip prefixes, labels or formatting from the entries without touching the combo list or `FULL_TEXT`. Special lines are resolved before cleaning, so `#Random` returns an already-cleaned random line.

* `clean_regex = False` — plain text match; the pattern is escaped, replacement is literal.
* `clean_regex = True` — regular expression; supports backreferences (`\1`, `\2`, ...) and `clean_case_insensitive`.
* Invalid regular expressions are ignored (the line is returned unchanged) instead of failing the run.

## Installation

### Method 1: Manual Installation
1. Open your terminal or command prompt.
2. Navigate to your ComfyUI custom nodes directory:
   ```bash
   cd ComfyUI/custom_nodes/
   ```
3. Clone this repository:
   ```bash
   git clone [https://github.com/YOUR_GITHUB_USERNAME/comfyui-dynamic-combo.git](https://github.com/YOUR_GITHUB_USERNAME/comfyui-dynamic-combo.git)
   ```
4. Restart your ComfyUI server.

### Method 2: Manual Installation
Search for **Dynamic Text-to-Combo Generator** inside the ComfyUI Manager interface and click **Install**.

## How To Use (Set / Get Workflow Setup)
To use this node to remote-control a strict dropdown (COMBO) selector field on another node:

1. Add the Dynamic Text-to-Combo Generator node to your graph.
2. Enter your selections in the `multiline_entries` box (one option per line).
3. Select your active choice from the populated `selected_value` dropdown list.
4. Route the `VALUE` output pin directly into a variable `Set Node`.
5. Go to your destination target node. Right-click the node and choose "Convert widget to input" for the dropdown field you want to override.
6. Place a corresponding `Get Node` and link its output wire directly into that newly exposed input slot.

## Example
<img width="1130" height="444" alt="image" src="https://github.com/user-attachments/assets/674ef92d-f713-4db5-8432-c957ba3affce" />

## License
Distributed under the MIT License. See `LICENSE` for more details.
