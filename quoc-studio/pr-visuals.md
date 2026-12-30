Visuals adapted from Dex Horthy's show-me skill: https://github.com/humanlayer/skills (plugins/show-me). Reads as part of quoc-studio.

# PR visuals without a flow

Use the flowchart alone, or one of these instead, beside the sentence it supports. Keep only the calls, files, states and boundaries the reader needs. Skip an option nobody would try.

- Logic as pseudocode:

```text
on(save)
  if content is unchanged
    return cached result
  write new content
```

- Runtime control flow as a call tree; UI structure as a component tree in the same shape, with the owning file in parentheses:

```text
submitForm
  createSession
    persistPrompt
    launchAgent
```

- File roles or a broad refactor as a shallow file tree:

```text
src/
├── commands/   # parses user actions
└── sessions/   # owns session state
```

- What changes inside a shape that already exists, as a `diff` of any of the forms above:

```diff
 submitForm
   createSession
     persistPrompt
+    expandSkillMention
     launchAgent
```

- Mostly new code, or a copyable target shape: the whole block.

