# Supplementing: document your own scope, line by line

When the insurer writes a scope for a roof you're replacing, it's often short.
Drip edge isn't on it. Ice and water is missing. Two layers came off and it pays for one.
You install all of it anyway, because code and the manufacturer require it.

This system compares the insurer's scope to **your** scope for the job, finds what's missing or under-measured, and builds a clean package: your estimate, with every difference marked and a photo, code section or receipt behind it.

## First, the legal line

**You are documenting and pricing your own scope of work. That's it.**

As the contractor, you can say what the roof needs, what you did, what it costs, and show the proof.
You should not, and this system should not:

- negotiate coverage, or argue about what the policy pays for,
- advocate for the homeowner, or act on their behalf with the insurer,
- invoke appraisal, or
- try to "get the claim approved."

In most states that's public adjusting, and it requires a license. The rules are different in every state, including who is allowed to send what to the insurer. Check your state's rules, and talk to a lawyer if you're not sure. Nothing here is legal advice.

The good news: a supplement built on proof doesn't need any of that. It just needs to be right.

## The workflow

```
Insurer's scope (PDF)  +  your measurement report  +  your photos and crew notes
   -> 1. Read       AI pulls every line off the insurer's scope, exactly as printed
   -> 2. Gather     AI pulls the facts from your measurements, photos and notes
   -> 3. Compare    plain code: your quantity vs. theirs, item by item, using the checklist
   -> 4. Prove      every difference gets a photo, code section or receipt, or it goes on hold
   -> 5. Write      your scope in the same layout, differences highlighted, one reason each
   -> 6. Review     a person checks every line before anything is sent
```

### 1. Read the insurer's scope

Hand the PDF to the AI and have it pull every line into a table: description, quantity, unit, unit price, tax, total. Exactly as printed. It's not deciding anything yet, just reading.

Also have it capture:

- The **price list** name printed on the scope (the region and date the unit prices come from).
- The **options on the shingle line**. Many scopes include starter and hip/ridge cap inside the shingle line. If so, adding them again as separate lines is a double count.
- Any lines that are **struck through** or listed as code-upgrade items.

Check the totals: the lines it pulled should add up to the scope's printed total. If they don't, it missed a line.

### 2. Gather your own facts

From your measurement report: measured squares, waste, eave, rake, ridge, hip and valley LF, pitch, and squares by pitch.

From your photos and crew notes: layers found, decking sheets replaced, flashing replaced, pipe jacks, chimneys, skylights, detach-and-reset items, two-story sections, and the permit receipt.

Have the AI record **where each fact came from** (which photo, which page of the report). That's what goes on the proof page later. A fact with no source isn't a fact yet.

Use real measurements here, not aerial estimates. Google's Solar data from the estimating system is fine for a first number. It is **not** good enough for a supplement. It has no linear footage, and on some roofs the area is badly off (one real roof read 11.33 squares when it was 21.70).

### 3. Compare, item by item

Go through [`checklist.md`](checklist.md) for every job. For each item:

- What does the insurer's scope have? (quantity, or nothing)
- What does your scope need? (quantity from the measurement report or the crew count)
- If yours is higher and you can prove it, that's a line.

Do this part in **plain code**, not with the AI. Each rule is simple math (drip edge = eaves + rakes, cap = ridge + hip, and so on). Code gives the same answer every time, and you can see exactly why.

House rules that keep a supplement clean:

- **Only list work that was done or that code or the manufacturer requires.**
- **Use the insurer's own unit price** when the item is already on their scope. Use your own price list only for items that aren't. Then nobody has to argue about price, only quantity and scope, and those you can prove.
- **Don't add O&P on a roof-only job**, don't bump waste, and don't upgrade vents on paper. See the "leave off" list in the checklist.

### 4. Every line needs proof, or it waits

For each difference, attach one of these:

- a **photo** (with its number in your photo set),
- a **code section** (from your locally adopted code, not just the IRC by default),
- a **receipt** (permit, dump loads), or
- the **measurement report** page.

If the proof isn't in hand yet, the line goes on an **internal hold list** instead of the package:

```
HOLD: [job]
- [Item], about $[amount]. Needs: [photo of X / paid permit receipt].
  Who's getting it: [name]. By: [date].
```

It goes on the scope once the proof shows up. This is the single habit that does the most for how your supplements get read. One unproven line makes every other line look suspect.

### 5. Write the package

One clean document in the same line-item layout the insurer uses:

- Your full scope, line for line. Lines that match theirs stay the same.
- Every added or changed line highlighted, with one plain sentence under it:

  ```
  Drip edge                                   305.00 LF
    Changed: scope shows 0 LF, installed 305 LF (eaves 180 + rakes 125).
    Required at eaves and rakes, IRC R905.2.8.5. See photos 14-17.
  ```

- A proof section at the end: photos, receipts and report pages, numbered the way the lines cite them. Attach only what you cite.
- A short, plain cover note: here's our scope for the work at this property, here's what's different and why. No coverage talk, no "approve this," no pressure.

Keep off the document: price per square, "our number vs. theirs" totals, and any opinion about the claim.

### 6. A person reviews it

Every package is a draft until a person reads every line. The AI reads documents and writes sentences. It doesn't get the last word. Nothing should send itself.

Also run a quick internal check: total / measured squares, before and after. If the jump is big, look again before it goes anywhere.

## What the AI does, and what it doesn't

| AI does | Plain code does | A person does |
|---|---|---|
| Reads the insurer's scope PDF into a table | Compares quantities, line by line | Reviews every line |
| Reads photos, notes and reports into facts, with sources | Prices every line | Decides what's held and what goes |
| Writes the one-sentence reasons | Adds up totals and tax | Sends it, the way their state allows |

Keeping the AI to reading and writing, and the math in code, is what makes this reliable. An AI doing arithmetic on a claim will eventually get one wrong, and you won't know which one.

## Files in this folder

- [`checklist.md`](checklist.md): the items that most often go missing, with quantity rules and code sections.
- [`prompt.md`](prompt.md): the build prompt. Paste it into your AI tool.
