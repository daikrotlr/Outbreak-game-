# Outbreak

A week-by-week zombie outbreak simulation across the continental United States, in a single HTML file. Up to 12 players each lead a camp, give it orders every week, and try to survive three years of infection, decay and disaster.

## Play it

Open `index.html` in any modern browser. No build step, no server, no dependencies.

To host it, enable GitHub Pages for this repository (Settings → Pages → deploy from the `main` branch, root folder). The game will be served at `https://<user>.github.io/Outbreak-game-/`.

## How a game works

- **Setup.** Pick 1 to 12 player camps, their starting locations and kits (including a boat camp anchored off a port), and tune the starting conditions in the Conditions panel.
- **Weekly orders.** Each camp sets work focus, rations, gate policy, noise, trading, workshop and expeditions, and buys building and training upgrades with credits. Tick *Auto-manage* to let the camp council decide. Set *Orders screen* to *Never* to let the game run straight through.
- **Time.** A Hearts of Iron style controller sets the speed. A full game is 156 weeks.

## Systems

**The outbreak**
- Bites, scratches and infected blood, with incubation from minutes to days.
- Zombies that are 70% blind but hear well, gather into hordes, besiege camps from just outside gun range, and rot over time.
- Virus evolution, a "hot strain" when the virus is losing, and mutations: runners, brutes and screamers.
- Environmental specials (bloaters, glowing, husks, charred, frozen) and 12 hybrids that combine a mutation with an environment, such as the blazer, whale, reactor and mummy.
- Species jumps to rats (gnawers), dogs (rot hounds), birds (carrion flocks) and seals (selkies).
- Leader infected, each with four environmental variants:
  - Matriarchs: infected who were pregnant when they turned. They hold territory and gather tougher broods.
  - Patriarchs: turned soldiers or long-lived killers. They gather hordes, pick the weakest camp, and attack from two sides.
  - Tamers: they command infected animals. Specialists include the Lord of Crows, Rat King, Houndmaster and Selkie Lord.

**Camps and people**
- Food, water, fuel, antibiotics and ammunition; rationing, aggression and fights.
- Jobs board and credits, upkeep, upgrades and training.
- Trade caravans and colonies of up to four camps.
- Pregnancy and births, including clinics that can deliver early when a mother is infected.
- Workshops for makeshift weapons, pipe bombs and Molotovs, and homemade rifles.
- Boat camps that walkers can't reach, at the cost of fuel and storm exposure.

**The world**
- Real regional weather and seasons: blizzards, hurricanes, tornadoes, wildfires, floods.
- Infrastructure decay: roads, buildings, plumbing, the power grid, nuclear plants and dams.
- Dam reservoirs that fill, spill and overtop; plant blackouts that need fuel trucked in.
- Regional substations, water plants, refineries and bridges that can be knocked out.
- Earthquakes on real fault zones, falling satellites, and failing GPS, phones and refrigeration.

**Rivals and research**
- Human factions: raider gangs, military remnants and cults appear over time. They make demands with a deadline, which a camp can answer by paying, trading, refusing or striking first. Cults also lure away residents.
- Cure research: special infected that are killed leave samples. A camp with a lab spends antibiotics to turn samples into progress. Milestones at 25%, 50% and 75% weaken the virus, treat infected residents and give partial immunity, and a finished cure protects every camp.

**People**
- Named survivors fill four roles in each camp: medic, gunsmith, scout and engineer. Each role has its own bonus. Their deaths and infections are logged, and someone steps up two weeks after a loss.
- A threat panel on each camp card lists what is coming, from nearby hordes and leader infected to faction deadlines and supply shortfalls, ranked by danger.

**Phases**
- A Rebuild phase begins when the infected are nearly gone. Careless rebuilding can bring the infection back, which triggers a lockdown.

**Setup and saves**
- Difficulty presets (Story, Standard, Nightmare, Custom), plus a short *How to play* guide under the title.
- Save and load, to the browser or to a file you can download and load later.

## Balance testing

`tools/` contains a headless test harness used to balance the game. It needs Python 3 and Playwright with Chromium.

```bash
pip install playwright && python -m playwright install chromium
cd tools
NG=6 python3 evaluate.py mytest     # 6 council-run games + 6 random-order games
```

`evaluate.py` prints a score (lower is better) built from penalties for early wipeouts, unstable first weeks, survivor counts outside the target band, stretches with no zombies, unspent credits, idle trade, council camps that never fall, how often games reach Rebuild, and how often the infection comes back. It also reports how often each disaster happened per game. Results are saved under `tools/runs/`.

The other scripts can be used directly:

- `build_harness.py` builds a test copy of the game with a `window.H.run()` hook.
- `run_games.py` plays a batch of games and saves the results as JSON.
