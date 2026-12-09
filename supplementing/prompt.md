# Build prompt: scope comparison and supplement package

Copy everything below the line into Claude, ChatGPT, Cursor or any AI coding tool.
Give it this whole `supplementing` folder too, so it can read `README.md` and `checklist.md`.
If you already built the estimating tool, give it that folder as well so it can reuse your price file.

Fill in the parts in [brackets] first.

---

I own a roofing company. I want you to build me a tool that compares an insurer's scope to my own scope for a roof, finds the line items that are missing or under-measured, and builds a documented package for my scope of work. I'm not a programmer, so explain each step in plain words and keep it simple enough that I can change the rules later.

Read `README.md` and `checklist.md` in this folder first. They explain the workflow and the rules. Follow them.

**Legal boundary (important).** This tool documents and prices the contractor's own scope of work. It must never write language that negotiates coverage, advocates for the homeowner, mentions appraisal, or asks for a claim to be "approved." No coverage opinions anywhere. If I ask for something that crosses that line, remind me. I'm in [state]. Rules vary by state.

**Inputs for each job**

- The insurer's scope (a PDF).
- My measurement report (a PDF, or numbers I type in): measured squares, waste %, eaves, rakes, ridge, hip and valley LF, pitch, squares by pitch.
- Photos and crew notes.
- My price file (a CSV with code, category, description, unit, unit price, material share; lines starting with `#` are comments).
- Anything I type in: layers found, decking sheets replaced, stories, permit fee, etc.

**Step 1: Read (AI).** Use AI to read the insurer's scope into a table, every line exactly as printed: description, quantity, unit, unit price, tax, total. Also capture the price list name, the options on the shingle line (does it include starter? hip/ridge cap?), and any struck-through or code-upgrade lines. Check that the lines add up to the printed total. If they don't, tell me.

**Step 2: Gather (AI).** Use AI to read my measurement report, photos and notes into facts. Every fact must record its source (photo number, report page, or "typed in by user"). If a fact has no source, mark it unconfirmed.

**Step 3: Compare (plain code, no AI).** For every item in `checklist.md`, compute my quantity with the rule in the checklist, compare it to the insurer's quantity, and list the difference. Rules:
- Only list items that were done or are required by code or the manufacturer.
- If the shingle line already includes starter or cap, don't add them again.
- My scope only lists work I did or will do. If the insurer's scope has a line I didn't do (or did less of), flag it for me to review. Don't quietly copy it onto my scope.
- No O&P on a roof-only job. No waste increase beyond the measurement report. No unit-price changes. No vent upgrades. No consumables.

**Step 4: Price (plain code, no AI).** If the insurer's scope already has the item, use the unit price printed on their scope. If not, use my price file. If it's in neither, leave the price blank and flag it. Sales tax at [my tax rate]% on the material share only. Never let AI do this math.

**Step 5: Prove or hold.** Each difference needs a photo, code section, receipt or report page. If it has none, put it on an internal hold list ("needs X to add") instead of the package. Code sections come from the 2021 IRC by default; let me change them to what my local building department enforces: [my state/city code edition, if you know it].

**Step 6: Write.** Produce:
1. A PDF of my scope in the same line-item layout as the insurer's (category, description, quantity, unit, unit price, tax, total). Lines that match theirs stay the same. Every added or changed line is highlighted with one plain sentence: their quantity, my quantity, what was done, the code section if any, and which photo or document shows it.
2. A proof section with the photos and documents, numbered the way the lines cite them. Only include what's cited.
3. A short, plain cover note describing my scope and what's different and why. No coverage language, no "please approve," no pressure.
4. An internal-only summary for me: the hold list, any flagged lines, and the price per square (total / measured squares) before and after. Never put price per square on the PDF.

**Rules for the whole tool**

- Nothing sends itself. Everything is a draft until I review it.
- API keys come from environment variables (for example `ANTHROPIC_API_KEY` or `OPENAI_API_KEY`). Never in the code, never committed. Add `.env` to `.gitignore`.
- Don't store homeowner info anywhere it doesn't need to be.

**How I want to run it**

[Pick one: "A simple web page on my laptop" / "A folder I drop files into" / "Whatever is simplest for someone who's never coded".]

**When you're done**

Give me step-by-step instructions to run it, then help me test it on [3] past jobs where I already know how the scope turned out, so I can see if it catches what I caught.
