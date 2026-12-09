# Instant estimating: address in, line-item estimate out

The goal: someone calls, you type in their address, and a few seconds later you have a line-item estimate in the format adjusters and homeowners are used to.
Priced with **your** numbers. Saved as a PDF.

It won't replace a real measurement. It gets you a solid first number on day one, before anyone climbs a ladder.

## The flow

```
Address
  -> 1. Geocode           address -> latitude / longitude
  -> 2. Google Solar API  lat / lng -> roof planes (area + pitch for each)
  -> 3. Roof numbers      squares, waste, predominant pitch, facet count
  -> 4. Line items        tear-off, shingles, underlayment, starter, drip edge... with quantities
  -> 5. Price             multiply by YOUR price list
  -> 6. PDF               the estimate, with the "approximate" note on it
```

Each step is small. Here's what happens in each.

### 1. Geocode the address

Google's Geocoding API turns "123 Main St, Anytown" into a latitude and longitude.
Use the same Google Cloud project and key as the Solar API. Turn on both APIs in the Google Cloud console.

Watch out for: rural addresses and new builds where the pin lands on the street or the middle of the lot instead of the house. Show the user the pin on a map so they can catch it.

### 2. Ask Google Solar for the roof

Call `buildingInsights:findClosest` with the lat / lng:

```
GET https://solar.googleapis.com/v1/buildingInsights:findClosest
    ?location.latitude=...&location.longitude=...&requiredQuality=MEDIUM&key=YOUR_KEY
```

It returns the building closest to that point, and a list of roof planes (`solarPotential.roofSegmentStats`).
Each plane has:

- `pitchDegrees`: the slope, in degrees
- `azimuthDegrees`: which way it faces
- `stats.areaMeters2`: the sloped surface area of that plane
- a bounding box (a rectangle around the plane, **not** its real outline)

Notes:

- Ask for `requiredQuality=MEDIUM`. If you ask for HIGH, Google says "not found" for a lot of rural addresses instead of giving you a lower-quality answer.
- A 404 means Google found no building within about 50 meters of the point. That's normal on new construction. It's not an error in your code.

[`solar_example.py`](solar_example.py) does steps 1 to 3 in about 150 lines. Run it first so you can see real output.

### 3. Turn it into roof numbers

| Number | How |
|---|---|
| Roof area (sq ft) | Add up `areaMeters2` for every plane, times 10.764 |
| Squares (measured) | Area / 100. **No waste yet.** |
| Waste | Your call. A common starting point is about 10% on a simple gable and 15% on a cut-up hip roof. Use what your crews actually use. |
| Squares to order / bill | Measured squares x (1 + waste) |
| Pitch for each plane | 12 x tan(pitchDegrees). 26.6 degrees is about 6/12. |
| Predominant pitch | The pitch that covers the **most area**, not the one that shows up most often |
| Facet count | The number of planes. **This is your accuracy warning light.** More below. |

Keep measured squares and waste-included squares separate everywhere. Tear-off and underlayment use measured squares. Field shingles use measured plus waste. Mixing those up is the most common estimating mistake there is.

### 4. Build the line items

Use the same layout an adjuster expects:

```
CAT  CODE          DESCRIPTION                                   QTY    UNIT   UNIT PRICE   TAX    TOTAL
RFG  TEAROFF       Tear off composition shingles                 24.50  SQ     ...
RFG  SHINGLE-LAM   Laminated comp. shingle roofing, w/out felt   27.50  SQ     ...
RFG  FELT-SYN      Synthetic underlayment                        24.50  SQ     ...
RFG  DRIP          Drip edge                                     210    LF     ...  (provisional)
...
```

The codes above are **our own example codes**. If you write in Xactimate, map each line in your price file to the matching Xactimate line.

What goes on almost every full replacement:

| Line | Quantity from | Unit |
|---|---|---|
| Tear-off | measured squares x layers | SQ |
| Field shingles | measured squares x (1 + waste) | SQ |
| Underlayment | measured squares | SQ |
| Ice and water barrier | eaves LF x 3 ft (one 36" course) + valleys LF x 3 ft, where your local code requires it | SF |
| Starter | eaves LF (plus rakes if you start the rakes) | LF |
| Drip edge | eaves LF + rakes LF | LF |
| Hip and ridge cap | ridge LF + hip LF | LF |
| Pipe jacks, vents, flashing | count from photos or the homeowner | EA / LF |
| Steep charge | squares at 7/12 and steeper | SQ |
| High-roof charge | squares on the 2-story part | SQ |
| Dumpster / haul-off | by squares and layers | EA |
| Permit | the actual fee | EA |

**The catch: Solar doesn't give you any lengths.** No eave, rake, ridge, hip or valley footage. Google only gives a rectangle around each plane, not its real edges, so there's no way to get those lengths from this data.

That means drip edge, starter, ice and water, valley metal and cap are all guesses until you have a real measurement. Two honest ways to handle it:

1. **Leave the line in and mark it provisional.** Use a rough rule of thumb (for example, perimeter is at least 4 x the square root of the footprint area, which undercounts on L-shaped houses). Print "provisional: confirm with measurement" on the line.
2. **Ask for the lengths.** Let the user type in eave, rake, ridge, hip and valley footage from a measurement report when they have one.

Never let the system quietly invent a length and print it like a measured number.

Also, in any of these cases, flag the roof instead of building the estimate:

- **9 or more facets.** See the accuracy numbers below. Don't auto-estimate these.
- **Under about 5 squares.** Google probably grabbed a shed or detached garage.
- **Over about 80 squares.** Probably a multi-building lot, or a commercial roof.
- **Sloped area smaller than the footprint area.** Physically impossible, so Google missed part of the roof.
- **A detached garage or shop on the property.** Solar only reads the closest building. Add it separately.

### 5. Price it with your own price list

Every unit price comes from **your** price file. See [`price-list.example.csv`](price-list.example.csv).
**Every number in that file is a fake example.** Replace all of them with your real numbers before you use it.

Also in the price file:

- **Material share** of each line (0 = all labor, 1 = all material). Sales tax goes on materials only, not labor, in most states. Check yours.
- **Category**, so the PDF can group lines.

Rules worth building in:

- **Do the pricing in plain code, not with the AI.** Quantity x unit price x tax should be math, not a guess. Use the AI to read things and write the wording. Never use it to do the arithmetic.
- **Check that every labor line is there** before you call the estimate done: tear-off, install, underlayment, starter, drip edge, cap, haul-off, plus steep and high charges when they apply. A missing tear-off line is a common way to lose money on a job.
- Keep your price per square (total / measured squares) as an **internal** sanity check. Don't print it on the estimate.

### 6. Make the PDF

Keep it clean:

- Your logo, the property address, the date.
- Line items grouped by category, with quantity, unit, unit price, tax and total.
- Provisional lines marked.
- At the bottom, in plain words: *"Measurements are from aerial data and are approximate. Final quantities are confirmed on site."*

Have a person look at every estimate before it goes out. Nothing in this system should ever send by itself.

## How accurate is Google Solar?

We checked Google Solar's squares against the **real measured squares on 124 jobs** we had already done, all residential, in Utah.

| Roof | Jobs | Average miss | Typical (median) miss | Within 10% | Within 20% |
|---|---|---|---|---|---|
| **8 facets or fewer** | 115 | 9.9% | 1.5% | 70% | 81% |
| **9 to 14 facets** | 8 | 42.6% | 41.2% | **0%** | 25% |
| 15 or more facets | 1 | way off (over 10x) | | 0% | 0% |

What that means in plain terms:

- **On simple roofs, the typical answer is close.** Half of them missed by 1.5% or less.
- **But sometimes it's badly wrong, and nothing in the data warns you.** Even on simple roofs, 1 in 10 missed by about a third or more, and the worst one missed by 66%. Overall, 84% landed within 25%.
- **On simple roofs it tended to read a little low**, about 5% on average.
- **On cut-up roofs it fell apart.** Not one roof with 9 to 14 facets came within 10%. Google chops complicated roofs into pieces and gets the area wrong between them. That's why the system should refuse to auto-estimate above 8 facets. That was about 1 job in 10 for us.
- **Google's "image quality" rating didn't help.** HIGH-quality imagery was no more accurate than MEDIUM. Facet count is the signal to watch, not image quality.
- **A real example:** one roof read **11.33 squares** from Solar. It actually measured **21.70**. Almost half the roof was missing.

So: use it to get a fast, reasonable first number. **Verify with a real measurement report, or a tape, before you order material or send anything to an insurer.**

Your area may be different from ours. Once you have it built, run your own past jobs through it and compare. That's the most useful test you can do.

## Files in this folder

- [`prompt.md`](prompt.md): the build prompt. Paste it into your AI tool.
- [`solar_example.py`](solar_example.py): the tiny Solar example. Run it first.
- [`price-list.example.csv`](price-list.example.csv): the shape of a price file. **Fake numbers.**
