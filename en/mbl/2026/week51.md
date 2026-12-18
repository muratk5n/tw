# Week 51

The Lever: "[Attacks] on Social Security isn’t random or
anomalous. Oligarchs hate Social Security because it invests in
plain-vanilla Treasury bonds and guarantees a benefit rather than
leaving your retirement security to the whims of stock market
gyrations and business cycles.

Oligarchs instead want Social Security turned into a pool of what they
often call 'dumb money' that can be skimmed for financial management
fees and invested in corporate America’s riskiest schemes. Think
crypto, artificial intelligence, and the data centers that this CEO
makes gas turbines for. If that happens, oligarchs get a twofer: They
get a massive new pool of capital for their companies, and if those
investments fail, those same oligarchs can run to Congress demanding a
corporate bailout in the name of preserving the value of Social
Security recipients’ retirement portfolio."

---

TAC: "If you were to ask a customer in a Kansas City barbershop when
and how we got involved in the conflict in Ukraine, he or she would
say in 2022, when the Russians—seemingly out of nowhere and without
provocation—launched their 'special military operation,' before being
driven back by the plucky Ukrainian Army, well supplied with American
and European weapons.

Fortunately, Americans can get some remedial education about our
country’s involvement in Ukraine by reading Stephen Kinzer’s *Boiling
Point: How America Brought War to Ukraine*. In it, he chronicles the
whole period of American involvement from the early Cold War in the
late 1940s through the new cold war between the United States and
Russia, of which the conflict in Ukraine has become an unfortunate and
increasingly dangerous theater. *Boiling Point* is comprehensive but
eminently readable. It has, in many places, the gripping prose and
narrative of a geopolitical and espionage potboiler. Sadly, it is not
fiction."

---

RU "Nazi regime in Ukraine" claims are in fact overblown. Due to
bizarre historical accidents and overlaps UA nationalists can be
circumstantially related to that German regime, but that does not make
them Nazi. If they abused Russians in the UA east, that wasn't because
of some Nazi-tied residual anti-Russia sentiment, they simply acted on
their own misguided extreme nationalism (fed, egged on by Americans
since WWII).

---

TAC: "[B]etween the First and Second World Wars... The western portion
of [Ukraine] was actually part of Poland while the area just east of
Rivne was Soviet Ukraine. This geography matters because the formative
national narrative for today’s Ukrainian nationalists selectively
draws upon it. Their George Washington figure is Stepan Bandera, a
Ukrainian nationalist who got his start fighting Poles rather than the
Soviets...

Bandera was closely attuned to other interwar nationalist movements,
including Mussolini’s Fascists and Hitler’s National
Socialists. Indeed, he sought to be part of this incipient European
fascist international... The Nazis were happy to use Bandera and his
followers for their own ends, but were not eager to take on an
independent Ukraine as a junior partner of the Axis...

Today Bandera and the UPA are lionized among hardline Ukrainian
nationalists (who had supposedly been reformed). Of course, this by no
means discredits all Ukrainian nationalism, but it adds a small kernel
of truth to the otherwise overblown Russian claim that they are
denazifying contemporary Ukraine. It is too bad that modern Ukraine
does not have more usable, and less unsavory, history as an
independent state upon which to build its modern national identity."

[[-]](https://www.theamericanconservative.com/boiling-over-in-ukraine/)

---

He was the only one stressing that point, almost everyone else was
commenting like a finance talking head, like an uber-capitalist jagoff

"[Lula] criticized the call for deregulation by the world’s major
economies to accelerate global development.. 'Betting on deregulation
is a recipe for catastrophe,' Lula said in his speech during the first
round of the G20 Summit’s plenary session, which focused on growth and
deregulation... He noted that decisions similar to the deregulation
proposed by Trump have only deepened global inequalities, and that the
neoliberal model has failed... 'For the first time in history, there
are more than 3,000 billionaires in the world. Meanwhile, poverty
still afflicts more than 800 million people.'"

---

None of the followers of this "ideology" strike me as particularly
bright. The kid who got busted for that crypto stuff, another
follower, was a complete douche. These are the type of people who are
generating excuses for keeping their wealth (they won't spend, they
will constantly be looking for 'the right cause' to spend it on, and
spend it slowly), and by their very existence create an obstacle for
the left.

---

NY Post: "Effective Altruism planted journalist behind TIME’s Dario
Amodei 'Person of the Year' cover.. [F]or those familiar with
the.. movement Amodei is strongly tied to, the nomination is [not]
surprising. The billionaire-backed movement is responsible for
embedding at least 80 journalists into major newsrooms in the US -
including TIME - to spread its specific vision of 'AI safety' and has
significant ties to Anthropic and its leader, as The Post previously
reported. The journalist who wrote the fawning profile for the TIME
cover story, tech writer Billy Perrigo, is linked to the Tarbell
Center for AI Journalism."

---

"@urbantruth.bsky.social@bsky.brid.gy

Don’t forget, The WAR ON WALKING has taken many forms around the
world. It’s often as simple as how we signal who space is and isn’t
for"

[[-]](https://cdn.bsky.app/img/feed_fullsize/plain/did:plc:thigatosnyxffhfeyxgaahdf/bafkreigguzmfvwrwtmx5sltp62rjvqetrq3n7ivfyhy764tdu43ugukpby)

---

One of the advantages of being on a FOSS and Unix system, u can DIY a
lot. Run `xev`, get the code, then

```
xmodmap -e "keycode [code] = Pointer_Button1"
```

---

Reassigned the "Windows key" on the laptop to be a left mouse click.

---

It's funny.. with good writing could even be better. Action characters
all in one place, there is the upset police chief, always in a bad
mood. "Shut up!"

\#COPS 

[[-]](https://youtu.be/YvR26Rcn8hQ?t=47)

---

Earthquake data does show that exact location for the explosion. It
must have been one big explosion.

```python
belgrade = (44.8, 20.4)
eres = u.eq_at(*belgrade, radius=500, ago=2, minmag=2)
u.map_coords(list(belgrade), eres, zoom=10, outfile="map08.html")
```

[[-]](map08.html)

---

Aletihad News: "Serbia holds national mourning for victims of factory
blasts...  The explosion occurred on Saturday, killing at least 11
people and injuring nearly 1,800. The force was registered as a
2.8-magnitude earthquake"

---

The new point came close to Sam Davey et al.'s estimate from their
book (yes they wrote an entire book for their MH370 analysis). My
estimate was close to Davey's, somewhat to the west, while Ulich/Boden
is more towards the east. The radio signal guy, Godfrey's, estimate is
way further east, closer to the Australian coast.

---

```python
import json, requests
qr = requests.get("https://trise5631.github.io/areas2.js").text
jres = json.loads(qr.replace("parseAreas(","").replace("})","}"))
cs = {"Lyne": list(reversed(jres["areas"]["LYNE"][0])),
      "Davey": [-38,88],
      "Ulich/Boden": [-37.5220, 89.0389]
      }
GCM = u.flip_c(jres["areas"]["GCM"])
polys = {"Godfrey": GCM}
u.map_coords([-19,110],cs, polys, zoom=4, outfile="map07.html")
```

[[-]](map07.html)

---

The same MH370 page links to a map showing the Ulich/Boden estimate.
I added it to my map.

---

MH370Map.com: "At 18:55:37 UTC on 7 March 2014 the American weather
satellite Suomi NPP photographed the sea north-west of Sumatra, 33
minutes after MH370 left military radar. Researchers Bobby Ulich and
F. Bodin have found a single point of light in that image, on open
sea, where the plane may have been flying south. If it is MH370, it is
the only sighting of the plane after radar lost it...

Why nobody saw it in 2014.. Suomi NPP images were checked after the
plane vanished. In late 2014 and early 2015 researchers went through
the visible and infrared bands, looking for contrails and for heat
from the plane, and found nothing. The night band, which is very
sensitive to faint light, was looked at too, but it was seen as too
noisy to read. Methods for pulling faint signals out of noisy data
have improved a lot since, which is what made a second look worth
doing...

Why it matters.. After 18:22 UTC everything known about MH370 comes
from seven satellite handshakes, which give distances, not
positions. Analysts have had to guess where and when the final turn
south happened. A fixed point at 18:55:37 would settle that, and
fitting a route to the handshakes becomes far more precise."

<img width='340' src='https://mh370map.com/img/claims/ulich-light-earlier-nights.jpg'/>

---

New data discovered just when the search resumed.. Great news

---

BBC: "MH370: Search for missing Malaysia Airlines jet resumes"

---

"An unexplained light on a 2014 satellite image may offer new clues
about the route of missing Malaysia Airlines flight MH370"

---

The Times of Israel: "Iran threatens: Ships that dock in Israel will
be banned from Hormuz for two years"

---

\#Ukraine \#WallyRashid

[[-]](https://tubechop.com/videos/shkWUO36ygilBgxUShsVP)

---

"Lenovo shipped 14.9 million PCs in the third quarter of this year,
more than any other company... That's nearly 1 in every four PCs
shipped worldwide. If any partner has a reason to keep Microsoft
happy, it's this one. Lenovo has offered Linux on some of its laptops
for years.  What changed is how plainly the price difference shows
up. When buyers configured a ThinkPad X1 Carbon, one of the best known
business laptops around on Lenovo's American store, swapping Windows
for Fedora or Ubuntu [Linux] cut the price by $140. In Canada, the gap
was 211 Canadian dollars. That gap is Lenovo's pricing, not a
Microsoft invoice. But it does something nobody in Redmond
wants. Every Windows laptop you've ever bought had a Windows feed
baked into the sticker price, and you never saw it. Here, it sits next
to a free alternative with a number attached"

---

It's Foss: "Lenovo Cuts the Windows Tax and offers Cheaper Laptops
with Linux Pre-installed.. in the U.S. and Canada"

---

UK gov's anti-Russia hysteria is foolish, that's another issue. The
empire is gone and they still act as if it still around, the Great
Game days are no more, yet they are going through the motions like
they are a serious player.

---

UK adopted a "Moscow only" targeting strategy for this reason afaik.
They target one important city assuring they can inflict some damage,
so the other side has to factor that in to their decision making
before an attack.

"UK's nuclear options are limited, they cannot strike deep into Russia"

---

As in GPU's being used on drones? Like that Russian drone that used an
NVidia chip?

GPUs on drones do not need the latest and greatest. The board found on
the drone is equivalent to an entry-level desktop gaming GPU. It
likely used a vision model (completely unrelated tech to LLMs), whose
update (if necessary) does not need large compute (ie high-end GPUs).
You can use open source models like R-CNN, Yolo - they've been around
since ~2015. Everyone knows them.

If the scare is about the use of **LLMs** for military applications,
previous argument on LLMs applies here - many open source models are
sufficient for military use, parsing through free text reports / data
to extract intelligence for example. 

---

???. For which type of applications?

"We need to stop the sale of NVidia's best chips to China, they are
using it for their military"

---

Big-Bang formulation and the Standard Model have problems other than
missing lithium but it's good to see the VPC approach addresses some
of the more pressing issues.

---

Gupta: "The standard model.. is not able to resolve the so called
'lithium problem': a gaping discrepancy exists between the observed
primordial lithium abundance and that predicted by the standard
model’s Big-Bang nucleosynthesis.. In this paper our attempt is to
resolve the lithium problem using the variable physical constant
approach. The concept of varying physical constants.. got traction
when Dirac in 1937 suggested the variation of the constant $G$ based
on his large number hypothesis.  Later, Brans and Dicke in 1961
developed the $G$ variation theory in which constant $G$ was raised to
the status of scalar field potential. Even Einstein, who developed his
ground breaking theory of special relativity based on the constancy of
the speed of light, considered its possible variation"

[[-]](https://arxiv.org/abs/2010.13628)

---

Rajendra Gupta: "Since Dirac predicted in 1937 possible variation of
gravitational constant and other coupling constants from his large
number hypothesis, efforts continue to determine such variation
without success. Such efforts focus on the variation of one constant
while assuming all others pegged to their currently measured
values. We show that the variations of the speed of light $c$, the
gravitational constant $G$, the Planck constant $h$, and the Boltzmann
constant $k$ are interrelated: $G \sim c^3 \sim h^{3/2} \sim k^{3/2}$. Thus,
constraining any one of the constants leads to inadvertently
constraining all the others. It may not be possible to determine the
variation of a constant without concurrently considering the variation
of others. We discuss several astrophysical observations that have
been explained recently with the concomitant variation of two or more
constants"

[[-]](https://arxiv.org/abs/2201.11667)

---

Wine Not - clever name

---

DCU = Dead Cinematic Universe. Haha

---

Michels: "This is my complaint in general.. about the current kind of
approach to AI.. 80% of it is not science. 80% of it is alchemy where
we just repeat things, [follow] recipes. It's recipes. You know, in
science, we don't talk about recipes. We talk about recipes in
alchemy. In science we talk about measurements and causes. So we need
to get the high fidelity data in order to actually form causal
theory. You shouldn't be guessing with a recipe. You should be
measuring the causal effects of the operations"

---

"@jonny@neuromatch.social

Everyone is saying this, but GTA 6 is an unmissable work of art. I
have had to impose strict time limits on myself because i just want to
keep playing this thing, I haven't been just hijacked by a video game
like this since i was a teenager. I'm on my second playthrough now to
pick up the things i missed and see the other endings, and all i'll
say about the ones I saw without spoiling is that it's so goddamn
gutsy to actively cultivate disgust and loss of control, and i've
never seen a game make in-game sense of reality so strong that there
was headroom to go back to flirting with a kind of desperate
unreality. incredible."

---

True

```python
u.get_yahoo_ticker(2026, "NVDA").tail(25).plot(grid=True)
```

<img width='340' src='https://media.mastodontech.de/media_attachments/files/117/766/723/792/180/690/original/6ea6f49fa896e670.jpg'/>

---

"@eniko@mastodon.gamedev.place

I see the 'bring back jensen huang by any means necessary' effect has
already completely evaporated"

---

MEE: "Sudan's RSF and Israel held discreet meetings over last two
years: Report.. According to an investigation, RSF delegations
traveled to Tel Aviv in 2025 and 2026"

---

