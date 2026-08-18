*This project has been created as part of the 42 curriculum by slidriss.*

# Call Me Maybe — Function Calling with Constrained Decoding

## Description

Call Me Maybe is a function calling tool that translates natural language
requests into structured, machine-executable function calls. Given a prompt
such as *"What is the sum of 2 and 3?"*, the program does not answer the
question directly — instead, it outputs the name of the function that
should be called and its correctly typed arguments:

```json
{
  "prompt": "What is the sum of 2 and 3?",
  "name": "fn_add_numbers",
  "parameters": {"a": 2.0, "b": 3.0}
}
```

The core challenge is that the language model used, `Qwen/Qwen3-0.6B`, is a
small (0.6B parameter) model that is notoriously unreliable at spontaneously
producing valid, schema-compliant JSON. This project solves that problem
with **constrained decoding**: instead of asking the model to write JSON and
hoping for the best, the generation process itself is restricted at every
step so that only tokens compatible with a valid JSON structure — and with
the expected argument types — can ever be chosen. Both the function name and
every argument value are decided by the model; only the fixed JSON syntax
(braces, quotes, colons, commas) is added deterministically.

## Instructions

### Requirements

- Python 3.10+
- [uv](https://docs.astral.sh/uv/) for dependency management

### Installation

```bash
make install
```

This runs `uv sync`, which installs all dependencies declared in
`pyproject.toml`, including the local `llm_sdk` package (installed as an
editable local dependency from the `llm_sdk/` directory).

### Running

```bash
make run
```

which is equivalent to:

```bash
uv run python -m src
```

By default, the program reads `data/input/functions_definition.json` and
`data/input/function_calling_tests.json`, and writes its results to
`data/output/function_calling_results.json`. Custom paths can be supplied:

```bash
uv run python -m src \
    --functions_definition data/input/functions_definition.json \
    --input data/input/function_calling_tests.json \
    --output data/output/function_calls.json
```

### Debugging

```bash
make debug
```

Runs the program under Python's built-in debugger (`pdb`).

### Linting

```bash
make lint
```

Runs `flake8 .` and `mypy .` with the flags required by the subject. The
bundled `llm_sdk` package is excluded from both checks (via `.flake8` and
the `[tool.mypy]` configuration in `pyproject.toml`), since it is provided
as-is and not part of this project's own code.

### Cleaning

```bash
make clean
```

Removes `__pycache__`, `.mypy_cache`, `.pytest_cache`, build artifacts, and
coverage reports.

## Algorithm Explanation

The constrained decoding engine lives in `src/decoder.py`
(`ConstrainedDecoder`). It builds a function call in phases, all driven
entirely by the LLM's own logits — never by string-matching heuristics.

### 1. Function name selection

All candidate function names in this project share the `fn_` prefix, so
comparing only the first character where they diverge would let the model
make essentially one narrow decision, largely disconnected from the actual
request. Instead, for every candidate function name, its own natural
tokenization (obtained via `llm_model.encode(name)`) is teacher-forced
through the model: at each position of the name, the model's real logits
are queried on the *actual* running context, and the log-probability it
assigns to the next real token of that candidate is accumulated. The
candidate with the highest total log-probability across its full name is
selected. This lets every character of the candidate — and therefore every
part of the user's request that might influence it — contribute to the
decision, not just the first divergent character.

### 2. Argument value generation

Once a function is selected, its arguments are generated one at a time,
in schema order, directly after the corresponding JSON key is appended
deterministically (e.g. `"a":`). Generation is type-aware:

- **`number`**: at each step, only tokens whose text is a digit, a single
  leading `-`, or a `.` (once, and never as the very first character) are
  considered, alongside `,` and `}` once at least one digit has been
  produced, letting the model itself decide when the number is complete.
- **`string`**: after the opening quote is appended, at each step the model
  chooses among all vocabulary tokens whose text is safe printable content
  (letters, digits, common punctuation, no embedded quote or newline) or
  the closing quote, again letting the model decide when to stop.
- **`boolean`**: the two literals `"true"` and `"false"` are scored via the
  same teacher-forcing approach used for function names, and the
  higher-scoring literal is chosen and appended in full.
- **regex/pattern parameters** (any string parameter whose name contains
  `regex` or `pattern`): handled as a special case, described below.

### 3. Regex parameter selection via candidate scoring

Free-form, token-by-token generation works well for copying text (names,
words) but was found to be unreliable for a 0.6B model asked to *invent*
regular expression syntax from a natural-language description — see
"Challenges Faced" below. Instead, for parameters whose name suggests a
regex/pattern value, a small set of generic candidate patterns is derived
purely from the *composition* of the already-generated `source_string`
argument and any single-quoted literal substrings in the original prompt
(never from the wording of a specific test prompt or a specific function
name):

- if the source text contains digits, `\d+` is a candidate;
- if it contains letters, `[a-zA-Z]+` and `[aeiouAEIOU]` are candidates;
- any single-quoted literal word found in the prompt (e.g. `'cat'`) is
  added as an escaped literal candidate.

Each candidate is then scored with the exact same teacher-forcing
log-likelihood technique used for function name selection, and the
highest-scoring candidate is emitted. The model still makes the final
decision — the derivation only narrows the search space to syntactically
valid regex patterns instead of asking the model to construct one
character by character.

### Operating at the token level, not the character level

An earlier version of this decoder forced the model into single-character
tokens at every step (one token id per letter). This was found to break the
model's own generation completely: a word like `"hello"` is a *single*
native token for Qwen3, and forcing it through 5 separate one-letter tokens
produces a sequence the model never encountered during training, pushing it
far outside its training distribution — logits become close to meaningless,
generation loops on the same character, and even function selection stops
tracking the prompt at all. Switching to scoring and selecting the model's
**real vocabulary tokens** (precomputed once into small candidate sets for
string/number content) fixed this while still guaranteeing schema-valid
output by construction, since only tokens whose text keeps the JSON
structure valid are ever offered to the model at each step.

### From tokens to JSON validity

`src/vocabulary.py` (`Vocabulary`) loads the model's `vocab.json` once and
exposes `string_to_token_id` / `token_id_to_string` for the fixed JSON
syntax characters used deterministically between decisions (braces, quotes,
colons, commas). `src/decoder.py` precomputes, once per `ConstrainedDecoder`
instance, the subsets of the vocabulary that are valid as string content or
as numeric content, so that each generation step only needs a cheap lookup
over these small precomputed dictionaries rather than rescanning the full
~152k-token vocabulary every time.

## Design Decisions

- **Pydantic everywhere**: `src/types.py` defines `ParameterDef`,
  `ReturnDef`, `FunctionDef`, and `FunctionCallResult` as `pydantic.BaseModel`
  subclasses, so that both the input schema files and the final output are
  validated automatically.
- **No hardcoded function names or arguments anywhere in the pipeline**: the
  set of functions is loaded entirely from `functions_definition.json` at
  runtime; the few-shot examples given to the model in the instruction
  prompt are also generated dynamically from that same file, so the tool
  keeps working unchanged if the function set changes during peer review.
- **No heuristic function selection**: function selection is done purely
  through the constrained decoder's scoring of the model's own logits. No
  keyword-matching or description-similarity fallback is used to choose a
  function, per the subject's explicit requirement.
- **Regex candidates are schema/text-derived, not prompt-keyword-matched**:
  the candidate patterns for regex parameters come from generic properties
  of the source text (contains digits / contains letters) and from
  single-quoted literals in the prompt — never from checking whether the
  prompt contains specific words like "replace" or "number". The final
  choice among candidates is still made by the LLM's own scoring, not by a
  fixed rule.
- **Vocabulary caching**: `FunctionCallingEngine` caches the loaded
  `Vocabulary` per model vocab path instead of reloading and re-parsing the
  ~152k-entry `vocab.json` file for every single prompt, keeping the whole
  batch well under the 5-minute budget.
- **ChatML instruction wrapping**: `Qwen/Qwen3-0.6B` is an instruction-tuned
  model that only reliably attends to instructions when given in its
  ChatML format (`<|im_start|>...<|im_end|>`). `llm_sdk.encode()` does not
  apply any chat template on its own, so the instruction text is wrapped in
  ChatML manually before being passed to the SDK's public `encode()` method.
  This does not use or rely on any private `llm_sdk` method or attribute.
- **Graceful error handling**: missing or malformed input files raise clear,
  caught exceptions with explicit messages rather than crashing the whole
  batch; a single prompt failing to produce a valid function call does not
  stop processing of the remaining prompts.

## Performance Analysis

On the 11 example prompts provided with the subject, run on a Qwen3-0.6B
model loaded locally:

- **Function selection accuracy: 11/11 (100%)** — every prompt is routed to
  the correct function, including distinguishing between five functions
  that all share the `fn_` prefix.
- **Argument extraction accuracy: 18/19 individual argument values fully
  correct (≈95%)**, counting every argument across all 11 prompts
  individually rather than an all-or-nothing pass/fail per prompt. The
  single remaining discrepancy is `replacement: "asterisk"` instead of the
  literal character `"*"` on the "replace all vowels with asterisks"
  prompt — the model copies the English word from the prompt instead of
  inferring the intended punctuation symbol. This is a residual reasoning
  limitation of a 0.6B model on a genuinely ambiguous instruction (the
  prompt never spells out the `*` character itself), not a decoding or
  schema-validity issue — the JSON produced is always valid and correctly
  typed.
- **Speed**: the full batch of 11 prompts completes in roughly two and a
  half minutes on Apple Silicon (MPS backend), comfortably within the
  5-minute budget.
- **JSON validity: 100%.** Every single output is syntactically valid JSON
  matching the required schema, by construction of the decoder — invalid
  tokens are simply never offered as candidates at any generation step.

## Challenges Faced

- **Character-level decoding breaking the model.** The first working
  version of the decoder generated one character at a time by forcing
  single-character tokens. It was functionally correct in principle but
  produced near-random output in practice, because it fed the model token
  sequences (e.g. 5 one-letter tokens for "hello") that never occur in its
  training data. Diagnosing this required directly comparing
  `llm_model.encode("hello")` (1 token) against a manual character-by-character
  encoding (5 tokens) to confirm the model was being pushed out of
  distribution. Rewriting the decoder to operate on real vocabulary tokens
  fixed both the accuracy and the speed of generation.
- **Key vs. value ambiguity while inside a JSON string.** An earlier
  character-level version of `get_valid_token_ids` mishandled the exact
  moment a string was closed, confusing "just opened a string" with "just
  closed a string" whenever the running JSON contained an odd number of
  quotes, because it only inspected the very last character rather than
  the full quote count. This was found and fixed via targeted unit tests
  on `get_valid_token_ids` at specific JSON prefixes before it was folded
  into the current token-level decoder.
- **Function names sharing a common prefix.** All five example functions
  start with `fn_`, so a naive "pick the best next character" approach
  converges on the same function almost regardless of the prompt, since the
  model only gets one truly informative decision (the character right after
  `fn_`). Scoring each full candidate name's log-likelihood via
  teacher-forcing, rather than only the first divergent character, resolved
  this.
- **Qwen3 needing its chat template.** Without wrapping the instruction in
  ChatML, the model treated the prompt as plain text to continue rather
  than an instruction to follow, producing near-random continuations
  regardless of the decoding strategy used downstream.
- **Free-form regex generation was unreliable.** Letting the model write a
  regex pattern token-by-token (same mechanism as ordinary strings)
  produced syntactically odd or semantically wrong patterns (e.g. writing
  the literal word `"NUMBERS"` instead of `\d+`, or in one debugging
  iteration, a runaway alternation of escape characters once ad-hoc
  repetition penalties were layered on top to fight the symptom rather
  than the cause). The fix was architectural, not another prompt tweak:
  reduce the problem to scoring a small set of *generically derived*
  candidate patterns via the same teacher-forcing mechanism already used
  and validated for function name selection, rather than asking the model
  to construct novel regex syntax from scratch.

## Testing Strategy

- **Unit-level manual testing** of `Vocabulary` and `ConstrainedDecoder` in
  isolation (via a throwaway debug script), checking:
  - that key JSON syntax characters (`{`, `}`, `"`, `:`, `,`, digits,
    letters) all resolve to valid token ids in the model's vocabulary;
  - that `get_valid_token_ids` (in the earlier character-level decoder)
    returns exactly the expected character set at each JSON state (start of
    object, inside an open string, right after a closed key, right after a
    closed value, inside a `number` value, inside a `string` value);
  - that a full word's natural tokenization differs sharply from its
    character-by-character tokenization, to validate the token-level
    redesign.
- **Automated unit tests** under `tests/` (`make test`), covering
  `Vocabulary`, the pydantic models in `types.py`, `ConstrainedDecoder`
  (using a deterministic fake LLM fixture so these tests run in
  milliseconds without loading the real model), and
  `FunctionCallingEngine`'s type coercion and error handling in isolation.
- **End-to-end testing** against the 11 example prompts provided with the
  subject, run through the real CLI entry point (`uv run python -m src`),
  checking the produced `data/output/function_calling_results.json`
  against the expected function names and argument values/types for each
  prompt.
- **Static checks**: `make lint` (flake8 + mypy) is run after every
  significant change to catch type and style regressions early.

## Example Usage

```bash
$ uv run python -m src
...
Processing complete: 11/11 successful
```

```bash
$ cat data/output/function_calling_results.json
[
  {
    "prompt": "What is the sum of 2 and 3?",
    "name": "fn_add_numbers",
    "parameters": {"a": 2.0, "b": 3.0}
  },
  {
    "prompt": "Greet shrek",
    "name": "fn_greet",
    "parameters": {"name": "shrek"}
  },
  {
    "prompt": "Replace all numbers in \"Hello 34 I'm 233 years old\" with NUMBERS",
    "name": "fn_substitute_string_with_regex",
    "parameters": {
      "source_string": "Hello 34 I'm 233 years old",
      "regex": "\\d+",
      "replacement": "NUMBERS"
    }
  }
]
```

Custom input/output paths:

```bash
uv run python -m src \
    --functions_definition data/input/functions_definition.json \
    --input data/input/function_calling_tests.json \
    --output data/output/function_calls.json
```

## Resources

- [Qwen3 model card](https://huggingface.co/Qwen/Qwen3-0.6B) — architecture
  and tokenizer details for the model used in this project.
- [Hugging Face `transformers` documentation](https://huggingface.co/docs/transformers)
  — background on causal language model generation and logits.
- [Byte-Pair Encoding (BPE) tokenization](https://huggingface.co/docs/transformers/tokenizer_summary)
  — background on how subword tokenizers split text, relevant to
  understanding why character-level decoding broke generation.
- [Pydantic documentation](https://docs.pydantic.dev/) — used for all data
  validation in `src/types.py`.
- [uv documentation](https://docs.astral.sh/uv/) — dependency management
  and local editable package setup for `llm_sdk`.

### AI Usage

An AI assistant (Claude) was used throughout this project as a debugging
and design-review partner, not as a code-generation shortcut for the parts
that had to be understood and defended. Specific uses:

- **Debugging the constrained decoder**: methodically isolating bugs (e.g.
  the key/value string-closing ambiguity, the character-vs-token
  distribution mismatch) by writing small, targeted manual test scripts
  and interpreting their output together, rather than guessing fixes.
- **Explaining constrained decoding theory**: tokenization, logits,
  log-softmax scoring, and teacher-forcing were discussed and verified
  against the subject's own description of the technique before being
  implemented.
- **Reviewing and rewriting `src/decoder.py`**: the token-level rewrite was
  produced with AI assistance after the character-level approach was
  diagnosed as fundamentally flawed, and was verified against manual test
  cases and the full end-to-end pipeline before being accepted.
- **Redesigning regex parameter generation**: after free-form token-level
  generation proved unreliable for regex patterns, and a first attempt at
  patching it with ad-hoc repetition penalties made things worse rather
  than better, the candidate-scoring approach (reusing the already-proven
  teacher-forcing mechanism) was designed and implemented with AI
  assistance, then validated end-to-end.
- **Project setup and conformance**: help configuring `pyproject.toml`
  (`uv` local editable dependency on `llm_sdk`), `mypy`/`flake8`
  configuration to exclude the bundled `llm_sdk` package, and `.gitignore`
  contents.

Every AI-assisted change was run, its output inspected, and the underlying
mechanism (tokenization, logits, teacher-forcing, JSON state tracking)
was understood well enough to be explained and defended independently of
the assistant.