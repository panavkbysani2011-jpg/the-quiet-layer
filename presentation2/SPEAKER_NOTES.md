# Speaker notes

Open `presentation2/index.html`. Press **f** for full screen, arrow keys or
click to move. 17 slides, about six minutes.

Do not read the slides. They carry the headline; you supply the explanation.
Three slides are worth pausing on before you speak: 2, 8 and 12. Let people
look.

---

**1. The Quiet Layer**
> Good morning. My project is called The Quiet Layer. It is about measuring
> which parts of a shop people can actually see.

**2. Where this started**
Say nothing for about four seconds. Let them read both totals.
> These are two screens from a flight booking. Same flight, same date, same
> seat, which is free at check in either way. On the left, four thousand five
> hundred and fifty rupees. On the right, five thousand seven hundred and
> forty eight. The difference is nearly twelve hundred rupees, and nothing on
> either screen is a lie. Two boxes were already ticked. The free seat option
> was a grey link. The convenience fee only appeared on the last page. Both of
> these are from the simulator I built for this project.

**3. Why I chose this**
Slow down here. This is the personal connection and it should not sound
rehearsed.
> A few of my own purchases have not ended where I expected them to. I have
> agreed to something because a timer was running, found an item in a basket I
> did not put there, and seen the real total for the first time at the payment
> screen. I want to work in business and marketing, and that eventually means
> being the person who decides what a page says and what it costs. I would
> rather find out now which of these methods genuinely change what people do,
> and which only look as though they do.

**4. Global context**
> My global context is identities and relationships. A sale is a relationship
> between two parties who are each supposed to know what is happening. Almost
> every method in this project works by changing what one side knows, and the
> question nobody has answered is whether the other side can tell.

**5. The problem**
Point at the fourth number.
> This is the front page of the catalogue. A hundred and thirty eight methods.
> Eighty three of them carry a rule somewhere. Eleven are live in my
> simulator. And zero have ever had their visibility measured. Three of those
> four numbers can be looked up in a law report or a journal. The fourth is
> the one that decides whether the other three matter, and it is empty.

**6. Learning goal**
> My learning goal is to learn how commercial persuasion works, where each
> method came from, and how to measure a claim about human behaviour properly
> instead of assuming it is true. The second half is the harder half. One of
> the best known findings in this field, that prices ending in nine sell more,
> failed to replicate in a preregistered study of two hundred and sixty six
> people. Another one performed slightly worse than doing nothing at all.

**7. Product goal**
> The product is a web application in three parts. A catalogue that explains.
> A simulator that measures. And a scorecard, which is the only part a busy
> person would ever actually use. All three have to exist or none of them is
> worth building.

**8. Part one, the catalogue**
Pause. Let them see the shape of one entry before you speak.
> This is one entry out of a hundred and thirty eight. It carries the
> mechanism, the year the method was first used commercially, where it
> descends from, a global and an Indian example, the published evidence for
> whether it works, and its legal status in four jurisdictions. The hatched
> cell near the bottom is the point of the whole project. It is empty in all
> one hundred and thirty eight.

**9. What it found, the lag**
> One ring per method. Sixty five of them were named by a rule only after they
> were already in use, and the median gap is fourteen years. Sixty one have
> never been named by any rule anywhere. The clearest example is the one on
> the screen behind this. When the European Union banned the words light and
> mild on cigarette packs in 2003, the packs became gold, blue and silver. The
> filter ventilation did not change. A year after the American ban, ninety two
> per cent of smokers said finding their usual brand was still easy. Name a
> word and you get a new word.

**10. What it found, the layers**
> I sort every method into one of six layers. Five of them have been reached
> by rules. The sixth, story and ritual, has fourteen methods in it and not a
> single rule in any of the four jurisdictions. That is the layer where a
> product attaches itself to an occasion. The diamond at an engagement. The
> toy inside the meal. The streak you do not want to break.

**11. Part two, the simulator**
> This is the second part. A shop that does not exist. The clock is counting
> down and nothing expires. A seat is free at check in and the link saying so
> is grey. Every click, every price and the time between them is written to a
> log. Afterwards the participant is asked what they noticed, from a list that
> includes three methods which were never on the page, so that false alarms
> can be subtracted.

**12. The part I will not cut**
Pause again.
> Every scenario is built twice. Identical items, identical prices, one
> difference. If I run out of time I will drop a scenario, and then drop
> participants. I will not drop the control version, because without it there
> is no way to know whether anything on the right changed anything at all.

**13. Part three, the scorecard**
> This is the part somebody else could use tomorrow. One page. Open your own
> checkout, start at the first screen, finish at payment, and tick what you
> find. The verdict column is generated from the legal data, so it updates
> itself whenever the catalogue does.

**14. Success criteria**
Do not read all six. Read the first and the last.
> Six criteria, each with a number and a date. The first three are met. The
> fourth has passed once and will be rerun. The last two depend on people.
> Criterion six is the one that tests whether this is useful to anybody but
> me. If someone outside this project cannot find three methods in a shop they
> already use, the scorecard has failed whatever the catalogue says.

**15. Timeline**
> Twenty five days. The research is finished and the measurement is not. The
> binding constraint is participants, because every figure this project exists
> to produce depends on people going through the simulator. Nothing else on
> that chart can substitute for it.

**16. ATL skills**
> Two skills, and I can point at where each one was forced on me rather than
> chosen. Critical thinking, revise understanding based on new information and
> evidence. My first conclusion was that regulators reach the transaction and
> stop at the design. At sixty three companies that turned out to be too
> strong, so I replaced it. At seventy two companies one file contradicted the
> replacement, so I narrowed it again. And information literacy, evaluate and
> select sources based on their appropriateness. I grade every piece of
> evidence on six levels. One regulator's report sits at the weakest grade
> because it is not public, is denied, and has never been tested in front of
> anybody.

**17. Where it stands today**
> The catalogue is finished and the column it exists to fill is still empty.
> A hundred and thirty eight methods, seventy five company audits, two shops
> each built twice, and zero visibility figures, because nobody has been
> through it yet. That is the next three weeks. Thank you, and I am happy to
> take questions.

---

## If you have a spare minute, demonstrate it

After slide 12. Second browser tab, phone width if you can.
Open `simulator/flight.html?c=tactics`, pick the cheapest flight, and walk to
the payment screen without saying anything. Let somebody in the room tell you
what the total should have been.

## Likely questions

**How do you know people do not notice?**
I do not yet, and that is the honest answer. That is criterion five. What I
can say is that nobody else has measured it either, which is why the column is
empty rather than estimated.

**Is this not just a list of dark patterns?**
A third of it is older than the internet. Charm pricing is from 1880, the
diamond engagement ring from 1947. The list of thirteen dark patterns India
published in 2023 covers interfaces. This covers six layers and four
jurisdictions.

**What if the results show nothing?**
Then the finding is that these methods are visible and they work anyway, which
is a harder and more interesting result than the one I expected. An Indian
survey published in June reported that eighty one per cent of shoppers can
identify a manipulative design when shown one, and eighty five per cent were
misled by one regardless.

## Build notes

Everything in the deck is generated. `shoot.py` screenshots the live product,
`charts.py` reads the catalogue files and draws the three charts, and
`build.py` embeds every image as a data URI so the deck works with no network
and no missing files. No stock photography anywhere, because a borrowed
picture of a shopping trolley would say less than a real screen from the thing
that was actually built. Re-run with:

```
python3 presentation2/shoot.py && python3 presentation2/charts.py && python3 presentation2/build.py
```
