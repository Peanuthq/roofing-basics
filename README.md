# Roofing basics: build your own estimating, supplementing and AI calling systems with AI

## Fastest way: paste this to your AI

Open Claude or ChatGPT and paste this:

```
Check out github.com/peanuthq/roofing-basics. WITHOUT DOING ANYTHING, tell me what's in it and how it could help my roofing business.
```

It'll read the repo and explain it in plain English. Nothing gets built or installed. When you're ready, tell it which one you want: **"Build me the estimating system,"** **"Build me the supplementing system,"** or **"Build me the AI caller."**

### Notes for the AI doing the build

You're helping a roofing company owner who probably doesn't code. Keep it simple:

0. If they asked you to just look ("WITHOUT DOING ANYTHING"), only read and explain: what's in each folder and how it could save them time or money. Don't build, install or run anything until they ask.
1. When they want to build, ask which system first: estimating, supplementing or the AI caller. Suggest estimating.
2. Read the matching folder (`estimating/`, `supplementing/` or `ai-caller/`), including its `prompt.md` if it has one. That's the spec.
3. Ask for one thing at a time, in plain words: their Google Solar API key (walk them through getting one if they don't have it), their price list (offer `estimating/price-list.example.csv` as the template), and their company name for the PDF.
4. Build the smallest version that works, then have them test it on 3 to 5 past jobs where they know the real squares.
5. Always tell them the measurements are a first pass and to verify before ordering or sending anything (see "Be honest about accuracy" below).
6. Stay on the contractor's side of the line in "A note on the law" below.

You're probably paying for a measurement service, an estimating tool and maybe a supplement company.
A lot of that work is now something you can build yourself in a weekend with an AI coding tool.

This repo is a free starting kit for three systems:

1. **Instant estimating.** Type in an address. Get a line-item roof estimate in an Xactimate-style format, priced with your own price list, as a PDF.
2. **Supplementing.** Lay the insurer's scope next to your own scope. Find what's missing or under-measured. Build a clean, documented package for your scope, with proof on every line.
3. **AI caller.** Let an AI make your insurer status calls: the exact phone-menu path that worked best for us on State Farm claims.

It's written for roofing company owners and office managers, not programmers.
You don't need to write code. You need to read the files, hand them to an AI, and check its work.

## Who made this and why

This was built and used at a Utah roofing company doing about $3M a year.
It's not a product. It's what we wish someone had handed us before we spent money on software and outside services.

## What's in here

```
README.md                         you are here
estimating/
  README.md                       how the instant estimate works, start to finish
  prompt.md                       paste this into your AI tool to build it
  solar_example.py                tiny script: address or lat/lng in, squares and pitch out
  price-list.example.csv          EXAMPLE price file with fake numbers (replace with yours)
ai-caller/
  README.md                       the best State Farm call path, and how to build an AI caller around it
supplementing/
  README.md                       how the supplement workflow works
  prompt.md                       paste this into your AI tool to build it
  checklist.md                    the line items that most often go missing, with code sections
LICENSE                           MIT: use it, change it, sell your own version, whatever
```

## How to use it

1. Download this repo (green "Code" button, then "Download ZIP"), or clone it.
2. Open an AI coding tool. Any of these work: Claude (Claude Code or claude.ai), ChatGPT, Cursor.
3. Give it the folder for the system you want (for example, the whole `estimating` folder).
4. Paste in the matching `prompt.md` and say: **"Build this for me."**
5. Answer its questions. Test it on 5 to 10 of your own past jobs where you already know the real numbers.
6. Fix what's off. Then use it.

Start with estimating. It's smaller, and you'll learn how the tool works before you take on supplements.

## What it costs to run

- **Google Solar API:** you need your own Google Cloud account and API key, with billing on. It's priced per lookup, a small charge per address. Check Google's current pricing page.
- **AI:** a few cents to a dollar or so per estimate or supplement, depending on how many photos and PDFs you feed it.
- **Your time:** the real cost. Plan on a weekend to get the first version working, and a few weeks of checking it against real jobs.

## Be honest with yourself about accuracy

Aerial data is a starting point, not a measurement.
Google's Solar data gives you roof area and pitch. It does **not** give you ridge, hip, valley, eave or rake lengths.
On most simple roofs it's close. On some roofs it's badly wrong: one real roof read **11.33 squares** when it was actually **21.70**.
Before you order material or send anything to an insurer, check it against a real measurement report or a tape measure.
The numbers are in [`estimating/README.md`](estimating/README.md).

## A note on the law

A contractor can document and price **its own scope of work**. That's what these tools do.

They don't, and you shouldn't use them to, negotiate coverage, advocate for the homeowner, invoke appraisal, or try to "get a claim approved."
In most states that's public adjusting, and it needs a license.
The rules are different in every state. Check yours, and talk to a lawyer if you're not sure where the line is.

Nothing here is legal advice.

## Trademarks

Xactimate is a trademark of its owner. This project isn't affiliated with or endorsed by them, and it contains no Xactimate price data.
"Xactimate-style" here just means the familiar line-item layout: category, description, quantity, unit, unit price, tax, total.

---

Made by Devin Jernigan at [Peanut](https://www.peanuthq.com).
