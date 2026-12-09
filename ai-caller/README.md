# AI caller: the best call path into State Farm claims

Your office probably spends hours a week on hold with insurers, just to ask "is the estimate written yet?"
An AI caller can make those status calls for you: dial, get through the phone menu, wait on hold, ask one clear question, and write down the answer.

This file is the phone-menu path that worked best for us on **State Farm property claims**, from a few hundred real calls made by a Utah roofing company between late 2025 and late 2026.
Phone menus change. Treat this as a starting point, and check it against a few live calls before you trust it.

## Before you build one

- **Only call about claims where you're the contractor and have a signed agreement on file.**
- **Ask status and document questions about your own scope.** Don't negotiate coverage or argue the claim. That's public adjusting in most states. (See the legal note in the main README.)
- **Say it's an AI.** Open with something like "This is an AI assistant calling for [Company], the contractor on this claim." Some states require that disclosure, and reps are more helpful when you're upfront.
- **Never let it guess a claim number.** A wrong or partial claim number was the #1 reason calls went nowhere.

## The call path

**Number:** (844) 458-4300. This is State Farm's main line for existing property claims.
**When:** Monday to Friday. Call mid-day, roughly 8 AM to 4 PM Mountain. After hours you get "office closed" with no voicemail.

The menu, step by step:

1. **Caller type.** "Customer or someone involved in a claim, say or press 1…" → **press 1**.
2. **Claim number or new claim.** This choice picks your route:
   - **Route A, live rep (best for most calls):** say **"continue"**. Go to step 3.
   - **Route B, the adjuster directly:** say the claim number, slowly, one character at a time. Go to "Route B" below.
3. **"If you have the extension, say or enter it; otherwise say continue."** → say **"continue"** once. Only say it again if a genuinely new prompt asks for an extension.
4. **Line of business.** → **press 3** (weather/catastrophe) for wind or hail, or just stay on the line. Press 4 for non-storm homeowner claims.
5. **"What state is your claim in?"** → say only the state name. Nothing else.
6. **"Are you a California resident?"** (this shows up sometimes) → **"No."**
7. **Queue.** If the quoted wait is over 20 minutes, take the callback. It keeps your place in line. When it asks for a name, give a first and last name.

When a rep picks up: name, company, "the contractor on this claim," then the claim number spelled out phonetically, then **one** specific question.

### Route B: straight to the adjuster

Say the claim number → give the named insured's **first name** → sometimes it asks for the insured's **date of birth** (have it, or the call fails) → say **"No"** to the text-link offer → you go to the adjuster's extension.

Expect voicemail. For us, the large majority of adjuster-routed calls ended in voicemail. If the line says they're busy, **press 1 right away** to leave a message instead of holding. Use Route B only when you need the adjuster personally. For anything a rep can do (send an estimate copy, check status, add a note, message the adjuster), Route A was much better: about two out of three calls that reached a rep got what they called for, and the median hold was about a minute.

## Rules the AI has to follow on this menu

- **Use the exact keywords:** the number, "continue," the state name, "No." Don't say "repeat," "thank you," "sure," "bye," or a full sentence to the menu.
- **Stay silent on hold.** The hold recording sometimes replays "if you have the extension, say it now." Answering it hung up our call.
- **Never give a phone number as an extension.** It gets read as "extension 0" and fails.
- **The menu hears background noise as an extension.** If it says "I heard extension 12345, is that correct?" and you didn't enter one, say **"No."**
- **Don't hold forever.** Over 20 minutes on hold never produced anything for us. Take the callback or try later in the day.
- **Before any transfer to an adjuster,** get their extension or direct number first. Transfers drop.

## Have this ready before it dials

1. The full claim number, double-checked (watch for V/B and I/L).
2. The named insured's first name, full name, and the property address.
3. The insured's date of birth, if you have it. Route B sometimes needs it.
4. The date of loss.
5. The date you sent your signed contract to the insurer.
6. Your company email and callback number, spelled out. Reps mishear domains.
7. The one question you're calling about.

## Leaving a voicemail

Under 45 seconds: who you are, the company, "contractor on claim [number, phonetic]," one ask, your callback number, then the claim number again. No homeowner name, address or date of birth on a voicemail.

## Building the caller

Any voice-AI platform that can dial out, press keypad tones, listen, and transcribe can run this. Hand this file to your AI coding tool and ask it to:

1. Build a caller that follows "The call path" above as a script, with keypad presses as tones and spoken answers as single keywords.
2. Take a claim number, insured name, date of loss and one question as input.
3. Save the transcript and a one-paragraph summary of the answer for each call.
4. Stop and flag the call for a person if the menu says something new, or if hold goes past 20 minutes.

Start by running it on 5 calls while a person listens, before you let it run alone.
