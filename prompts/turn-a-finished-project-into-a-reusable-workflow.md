# Turn a Finished Project Into a Reusable Workflow

**Audience:** Workplace

## Purpose

Turn a completed project into a reusable prompt, template, playbook, or skill that captures the decisions and checks that made it work.

## When to use it

Paste this into the project conversation after you have a final result to work from.

## Copy-ready prompt

```text
GOAL

Turn the project we just completed into something I can use the next time I do similar work. Choose the simplest format that preserves what made the final result successful. Explain your choice in one sentence, then build it in the same response.

CONTEXT

Capture the workflow that led to the final result, including corrections made along the way. Keep the steps, decisions, constraints, and quality checks that affected the outcome. Replace details that change from project to project with clear [PLACEHOLDERS]. Turn sensitive details into generic placeholders.

SOURCE

Use this conversation and any project files I provided. Give priority to the latest approved decisions and final deliverables. Use earlier attempts to identify pitfalls worth avoiding. Flag any important assumptions and ask one focused question only if a missing detail would materially change what you create.

EXPECTATION

Choose one primary format:

- Prompt — One well-scoped request can produce the result. Use Goal, Context, Source, and Expectation.
- Template — The main thing I need to reuse is a consistent structure. Include fill-in fields and brief guidance where needed.
- Playbook — The work spans stages, tools, or people. Include the sequence, decision points, and checks that tell me when to move on.
- Skill — The assistant needs persistent instructions for a recurring workflow with decisions, tools, or reference materials. Use the current platform’s skill format. Ask which platform to target only if it’s unclear.

Give the result a descriptive title and a one-sentence description of when to use it. Include the inputs I need, the instructions or structure, the expected output, and a short way to check the result. Make it usable in a fresh conversation without access to this project.
```

## Customize before running

- In the original conversation, paste the prompt after the final version is agreed. Identify the final file or message if several versions appear in the conversation.
- In a fresh conversation, provide the final deliverable, a short account of how you got there, and the decisions or checks you want to carry forward.

## Example output

*Fictional example based on a completed series of internal software rollout updates.*

**Weekly Rollout Update Template**

Use this template to give a project team a weekly update on a software rollout. A template fits because each update uses the same sections with new information.

- **Status** — [WHAT CHANGED THIS WEEK]
- **Confirmed decisions** — [DECISION AND SOURCE]
- **Actions** — [ACTION, OWNER, AND DUE DATE]
- **Open questions** — [QUESTION AND NEXT CHECK]

Before sharing, check each decision against the meeting notes and mark any unconfirmed owner or date as pending.

## Check before using

- The selected format fits the work and can be used in a fresh conversation.
- The instructions reflect the final version and preserve consequential corrections.
- Details that vary have clear placeholders.
- The expected output includes a check you can actually perform.
