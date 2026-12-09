# Build prompt: instant roof estimate

Copy everything below the line into Claude, ChatGPT, Cursor or any AI coding tool.
Give it this whole `estimating` folder too, so it can read `README.md`, `solar_example.py` and `price-list.example.csv`.

Fill in the parts in [brackets] first.

---

I own a roofing company. I want you to build me a small, simple tool that makes an instant roof estimate from an address. I'm not a programmer, so explain each step in plain words, tell me exactly what to install and click, and keep the code simple enough that I can come back and change prices later.

Read `README.md`, `solar_example.py` and `price-list.example.csv` in this folder first. They explain the whole flow and the rules. Follow them.

**What it should do**

1. I type in a property address.
2. It turns the address into a latitude / longitude with Google's Geocoding API and shows me the pin on a map, so I can catch a wrong pin.
3. It calls Google's Solar API (`buildingInsights:findClosest`, `requiredQuality=MEDIUM`) and gets the roof planes.
4. It works out: roof area, measured squares (no waste), predominant pitch (by area, not by count), facet count, and the pitch of each plane.
5. It lets me set the waste % (default [10]%), number of layers (default 1), number of stories (default 1), and optionally type in eave, rake, ridge, hip and valley footage from a measurement report. Also counts for pipe jacks and other penetrations.
6. It builds the line items in an Xactimate-style layout: category, code, description, quantity, unit, unit price, tax, total. Use the line list and quantity rules in `README.md`.
7. It prices every line from MY price file, which is a CSV shaped like `price-list.example.csv`. Lines that start with `#` are comments. I'll replace the example numbers with my real ones. Never make up a price. If a line has no price in my file, show it with a blank price and flag it.
8. It makes a clean PDF with my logo, the address, the date, the lines grouped by category, subtotal, tax and total.
9. It saves each estimate so I can find it later.

**Rules you must follow**

- Pricing and quantities are plain code: quantity x unit price, plus sales tax at [my tax rate]% on the material share of each line only. Do not use AI to do any math.
- Keep measured squares and waste-included squares separate. Tear-off and underlayment use measured squares. Field shingles use measured squares plus waste.
- Google Solar gives NO eave, rake, ridge, hip or valley lengths. If I didn't type those in, the lines that need them (drip edge, starter, ice and water, valley metal, hip and ridge cap) must still appear, but marked "provisional: confirm with measurement" on the screen and on the PDF. Never print a guessed length as if it were measured.
- Add the steep charge for squares at 7/12 and steeper, and the high-roof charge when it's 2 stories or more.
- Before an estimate can be saved as final, check that every labor line is on it: tear-off (one per layer), shingle install, underlayment, starter, drip edge, hip and ridge cap, haul-off, plus steep and high charges when they apply. If one is missing, tell me which one.
- Do NOT build an estimate, just show a warning, when: the roof has 9 or more facets, it's under 5 squares, it's over 80 squares, or the sloped area is smaller than the footprint area. The README explains why.
- Every PDF says at the bottom: "Measurements are from aerial data and are approximate. Final quantities are confirmed on site."
- Show me price per square (total / measured squares) on screen as a sanity check. Never print it on the PDF.
- The Google API key comes from an environment variable named `GOOGLE_SOLAR_API_KEY`. Never put it in the code, never commit it, and add a `.env` file to `.gitignore`.
- Nothing sends itself. I review every estimate before anyone sees it.

**How I want to run it**

[Pick one: "A simple web page I can open on my laptop" / "A Google Sheet with a button" / "Whatever is simplest for someone who's never coded".]

**When you're done**

- Give me step-by-step instructions to run it.
- Help me test it on 5 past jobs where I already know the real squares: [list 5 of your own past job addresses here, or say "I'll give you these after"]. Show me Solar's squares next to the real squares for each, and the % difference.
