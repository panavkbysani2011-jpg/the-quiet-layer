# Image plan

I pulled every image out of the exemplar PDF and looked at them. Here is what
they actually did, and what you should do instead.

---

## What the exemplar actually contains

**25 images across 16 pages.** Not evenly spread. They cluster:

| Pages | Images | What they were |
|---|---|---|
| 1 to 3 | 8 | Personal context and planning tables |
| 4 to 6 | 0 | Pure text, the success criteria tables |
| 7 to 8 | 4 | Research and process |
| 10 to 12 | 11 | The build and the finished product |
| 13 to 14 | 0 | Pure reflection text |
| 15 | 2 | Final evaluation |

**Two lessons from that shape:**

1. **Text-only pages are fine.** Pages 4, 5, 6, 13 and 14 have no images at all.
   Do not feel you must decorate every page.
2. **Images cluster where you are showing, not telling.** Planning and building
   get pictures. Reflection does not.

**The photographs were ordinary.** A phone photo of a round wooden table top
shot from above on a dark surface. The finished table against a brick wall with
a vase on it. A slightly blurry shot of an exhibition stand. None of them are
studio quality. That is genuinely reassuring: yours do not need to be either.

---

## Your problem, and the honest answer to it

You asked whether you can recreate that kind of thing in real life. Partly.

The exemplar had a physical product, so photographing it was easy. Yours is
software, so you have two sources of images:

- **Screen images** which you already have, and which are strong
- **Physical images** from the build in `BUILD_PLAN.md`, which you do not have yet

The build is what gives you the equivalent of their table photographs. Without
it your portfolio is all screenshots, and that is the main visual weakness.

---

## The plan: 20 images

Matches their density. Roughly one per page, clustered in the right places.

### Already exist, just insert them, 8 images

| ID | Image | File |
|---|---|---|
| A1 | Project planner Gantt chart | `design/planner.png`, edit dates first |
| B1 | Conventional vs optimised, two chips | `presentation/img/two_human.png`, `two_grown.png` |
| B2 | Conventional vs optimised, one chip | `presentation/img/one_human.png`, `one_grown.png` |
| B3 | Grid convergence chart | `figures/fig1_validation.png` |
| B4 | Head to head comparison chart | `figures/fig2_head_to_head.png` |
| B5 | Performance across materials | `figures/fig3_regime.png` |
| B6 | Shapes across thermal regimes | `figures/fig4_regime_shapes.png` |
| Cover | Title page | `design/cover.pdf` |

### Take on your phone, 20 minutes, 5 images

No skill required. Their photos were plain phone shots.

| ID | Image | How |
|---|---|---|
| A2 | **Early sketch** | Draw the problem on paper. A square, a chip in the middle, fins radiating out, arrows for heat. Then a second sketch with two chips in corners and a question mark. Photograph it flat under a desk lamp. Messy is better, it is meant to look like an early sketch |
| A3 | **Your handwritten notes** | One page of your working, the conduction length formula, whatever you scribbled while thinking. Dated |
| B7 | **Your workspace** | Wherever you actually worked. Laptop open on the tool, notes beside it. One shot, straight on |
| C1 | **Handwritten journal page** | One dated page recording what you saw when you ran the experiments. This is the most convincing document in any portfolio because it cannot be generated |
| C2 | **You working** | Get someone to photograph you at the laptop or doing the build. The exemplar had shots of the person at work |

### Screenshots, 15 minutes, 3 images

| ID | Image | How |
|---|---|---|
| B8 | **The tool mid-run** | Open the tool, two chips, thin steel, press Evolve, screenshot while the graph is still moving |
| B9 | **Your Git history** | Run `git log --oneline` in a terminal, screenshot it. Dated proof of work over months |
| B10 | **Your code** | Open the solver in your editor, screenshot a screen of it. Do not include more than one screen, nobody reads it |

### From the build, 4 images

These are the ones that turn the portfolio around. All from `BUILD_PLAN.md`.

| ID | Image | How |
|---|---|---|
| B11 | **The two cut plates side by side** | On a plain surface, shot from directly above. This is your equivalent of their table top photo |
| B12 | **Kitchen scale showing equal mass** | Both weights, two photos or one of each. Proves the comparison was fair |
| B13 | **The test rig wired up** | Plate, resistors, thermometer, power supply. Shot from above or at a slight angle |
| C3 | **Warm-up curve** | Plot your temperature readings against time. Make it in Google Sheets, it does not need to be fancy |

---

## Where they go

| Section | Images | Count |
|---|---|---|
| Cover | Title page | 1 |
| Criterion A | A1 planner, A2 sketch, A3 notes | 3 |
| Criterion A, success criteria | none, text only | 0 |
| Criterion B, research | B3 convergence, B10 code | 2 |
| Criterion B, the physics | B5 materials, B6 shapes | 2 |
| Criterion B, building | B7 workspace, B8 tool, B9 git | 3 |
| Criterion B, the build | B11 plates, B12 scale, B13 rig | 3 |
| Criterion B, results | B1 two chips, B2 one chip, B4 head to head | 3 |
| Criterion C, evaluation | C3 warm-up curve | 1 |
| Criterion C, reflection | C1 journal, C2 you working | 2 |
| **Total** | | **20** |

Leave the success criteria section and most of the reflection as text. The
exemplar did the same and it reads as confident rather than empty.

---

## Captions

Every image needs one. Format:

> **Specimen B11.** The two cut aluminium plates, conventional design on the
> left and optimised on the right, each weighing 41 grams.

Rules:
- Number it
- Say what it shows, factually
- Include a number if you have one
- One sentence, two at most
- Never include an image you do not refer to in the text

---

## Photography tips, thirty seconds of reading

The exemplar photos were plain and that was fine, but these four things cost
nothing and make a visible difference:

1. **Daylight near a window.** Never use flash on metal, it blows out.
2. **Shoot straight down** for anything flat. Phone parallel to the table.
3. **Plain background.** A sheet of white or dark paper under the object.
4. **Fill the frame.** Get close. Cropping later loses quality.

For the plates specifically: dark background makes bare aluminium stand out.
Their table photo used exactly this, a dark wooden surface under light wood.

---

## What to tell Gemini

Paste this:

> I have 20 images planned for my portfolio, numbered as specimens A1 to A3, B1
> to B13, and C1 to C3. As you write each section, tell me which specimen to
> insert and where, and write the caption for it. Caption format is:
> "Specimen B11. Factual description including a number where I have one."
>
> Do not invent specimens I have not listed. If a section needs evidence I do
> not have, say so and I will create it.
>
> My images are: a project planner, an early hand sketch, handwritten working
> notes, heat map comparisons from my simulation, validation charts, a
> screenshot of the tool running, my Git history, a screenshot of the solver
> code, a photo of my workspace, photos of two cut aluminium plates, a kitchen
> scale proving equal mass, the test rig, a warm-up curve, a handwritten journal
> page, and a photo of me working.

---

## Priority order

If you only do some of this:

1. **A2 early sketch.** Five minutes, and it is the single most personal image
   available to you
2. **C1 handwritten journal page.** Ten minutes, cannot be faked, examiners
   notice
3. **B11 the two plates.** Requires the build, but it is your equivalent of
   their finished table photograph
4. **B7 workspace and C2 you working.** Two minutes each, and they make the
   whole thing feel inhabited
5. Everything else already exists and just needs inserting
