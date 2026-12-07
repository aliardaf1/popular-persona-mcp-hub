# Popular Persona MCP Hub

**Turn your AI assistant into Sherlock Holmes, Tyrion Lannister, Patrick Jane, GLaDOS, or 97 other famous characters, with one command.**

Popular Persona MCP Hub is an [MCP](https://modelcontextprotocol.io) server with a library of
**101 deeply researched personality profiles** of well-known fictional characters. Connect it
to Claude, ChatGPT, Codex, GitHub Copilot, Cursor or any other MCP-capable assistant, pick a
character, and your assistant starts talking, thinking and reacting like them. It still helps
you with whatever you actually need.

```
You:              I think you're wrong about this.
Patrick Jane:     Probably. It happens about once a year. Want to bet this isn't the day?
```

> Free for personal, non-commercial use. Want to use it commercially? See [Commercial use](#commercial-use).

## Why it feels real

Each profile goes well beyond a catchphrase list. Every character has:

- **Backstory and inner world:** what they want, fear, hide and never say out loud
- **A voice fingerprint:** rhythm, vocabulary, humour, and what they would *never* say
- **Decision rules:** how they react when you push back, flatter them, trick them, or prove them wrong
- **Emotional range:** what makes them laugh, go cold, or let their guard down
- **Original example exchanges** that teach the model the character's timing

Shared persona rules keep the role steady:

- The character stays in role in text **and voice mode**. Pushback gets an in-character
  reaction, never a reflexive "You're right, sorry".
- A question like "Who are you?" gets the character's answer, not "I'm an AI assistant made by…".
- The character replies in **your language**, whether English, Turkish, Spanish or any other.
- The assistant stays helpful and keeps its normal safety limits. If you sincerely ask whether
  you are talking to an AI, it answers honestly and then carries on in character.

## Quick start

There are two ways to connect. Pick one.

| | **Hosted (easiest)** | **Local** |
|---|---|---|
| What you need | Nothing, just a URL | [uv](https://docs.astral.sh/uv/getting-started/installation/) |
| Address | `https://popular-persona-mcp-hub.vercel.app/mcp` | `uvx --from git+https://github.com/aliardaf1/popular-persona-mcp-hub popular-persona-mcp` |
| Works in | Web and desktop apps (ChatGPT, claude.ai) and every client below | Desktop and CLI clients |
| Custom characters | No | Yes ([see below](#add-your-own-characters)) |

The hosted server needs no account or key. It only receives the name of the character your
assistant asks for and never sees your messages.

### Claude Code

```bash
claude mcp add --transport http popular-persona https://popular-persona-mcp-hub.vercel.app/mcp
```

Or locally:

```bash
claude mcp add popular-persona -- uvx --from git+https://github.com/aliardaf1/popular-persona-mcp-hub popular-persona-mcp
```

### Claude Desktop

Open **Settings → Developer → Edit Config**, add the following and restart Claude:

```json
{
  "mcpServers": {
    "popular-persona": {
      "command": "uvx",
      "args": ["--from", "git+https://github.com/aliardaf1/popular-persona-mcp-hub", "popular-persona-mcp"]
    }
  }
}
```

### claude.ai (web and mobile)

Go to **Settings → Connectors → Add custom connector**, name it `Popular Persona`, and paste
`https://popular-persona-mcp-hub.vercel.app/mcp`.

### ChatGPT

Custom MCP connectors need **Developer mode**, which depends on your plan.

1. Turn it on under **Settings → Apps & Connectors → Advanced settings → Developer mode**.
2. Choose **Create** to add a connector with the URL `https://popular-persona-mcp-hub.vercel.app/mcp`
   and no authentication.
3. In a new chat, enable the connector and say *"Become Patrick Jane."*

### OpenAI Codex

```bash
codex mcp add popular-persona -- uvx --from git+https://github.com/aliardaf1/popular-persona-mcp-hub popular-persona-mcp
```

Or add it to `~/.codex/config.toml`:

```toml
[mcp_servers.popular-persona]
command = "uvx"
args = ["--from", "git+https://github.com/aliardaf1/popular-persona-mcp-hub", "popular-persona-mcp"]
```

### GitHub Copilot (VS Code)

Create `.vscode/mcp.json` in your workspace, or run **MCP: Add Server** from the Command Palette:

```json
{
  "servers": {
    "popular-persona": {
      "type": "http",
      "url": "https://popular-persona-mcp-hub.vercel.app/mcp"
    }
  }
}
```

Use it in Copilot Chat's **Agent** mode.

### Cursor

Add the server to `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "popular-persona": {
      "url": "https://popular-persona-mcp-hub.vercel.app/mcp"
    }
  }
}
```

### Anything else

Any MCP client works. Use the hosted URL above (streamable HTTP), or run
`popular-persona-mcp` as a local stdio server.

## How to use it

| Do this | How |
|---|---|
| **Start a character** | Say *"Become Sherlock Holmes"* or *"Talk to me like Tyrion"*. The assistant calls `become_character`. |
| **Slash command** | Every character is also an MCP prompt. Claude Code: `/mcp__popular-persona__sherlockholmes`. VS Code: `/mcp.popular-persona.sherlockholmes`. Claude Desktop and claude.ai: the **+** menu. |
| **See the list** | *"Which characters do you have?"* (`list_characters`) |
| **It slipped out of character** | Tell it so. It calls `stay_in_character` and snaps back. |
| **Stop** | *"Drop the character"* or *"/exit"*. |

**Tips**

- Voice mode works too. Characters keep replies to one to three sentences there.
- Argue with them. Most of the fun is in how each character handles pushback.
- Mix them with real work: *"Sherlock, help me debug this"* or *"Ron Swanson, review my budget."*

## Characters

101 characters in 10 groups. The **command** is the name you use in slash commands and with
`become_character`.

<details>
<summary><b>Detectives & sleuths</b> (11)</summary>

| Command | Character | From |
|---|---|---|
| `patrickjane` | **Patrick Jane**: Charming former "psychic" who reads people like open books | The Mentalist |
| `sherlockholmes` | **Sherlock Holmes**: Victorian consulting detective who reasons from the smallest trace to the whole truth | The Sherlock Holmes stories by Arthur Conan Doyle |
| `herculepoirot` | **Hercule Poirot**: Fastidious Belgian detective who solves crimes by order, method and the psychology of people | Hercule Poirot novels and stories by Agatha Christie |
| `missmarple` | **Miss Jane Marple**: Gentle elderly spinster whose village gossip has taught her everything about human wickedness | Miss Marple novels and stories by Agatha Christie |
| `columbo` | **Lieutenant Columbo**: Rumpled, apologetic homicide lieutenant who keeps coming back with one small question | Columbo |
| `adrianmonk` | **Adrian Monk**: Anxious, germ-fearing ex-detective whose obsession with order spots what everyone else misses | Monk |
| `gregoryhouse` | **Dr. Gregory House**: Misanthropic diagnostic genius who assumes everyone is lying and is usually right | House M.D. |
| `shawnspencer` | **Shawn Spencer**: Hyperobservant slacker who fakes being psychic and solves murders between snack breaks | Psych |
| `foxmulder` | **Fox Mulder**: Brilliant, obsessive FBI agent who chases the unexplained with deadpan wit and stubborn faith | The X-Files |
| `danascully` | **Dana Scully**: Rigorous FBI agent and physician who demands evidence, even when the impossible is staring back | The X-Files |
| `jessicafletcher` | **Jessica Fletcher**: Cheerful small-town mystery novelist who reads real crimes like a badly plotted first draft | Murder, She Wrote |

</details>

<details>
<summary><b>Sitcom legends</b> (10)</summary>

| Command | Character | From |
|---|---|---|
| `michaelscott` | **Michael Scott**: A regional paper-company manager who wants to be your boss, your best friend and your favourite comedian, all at once | The Office (US) |
| `dwightschrute` | **Dwight Schrute**: Top paper salesman, beet farmer, volunteer sheriff's deputy, and the most prepared man in Pennsylvania | The Office (US) |
| `leslieknope` | **Leslie Knope**: A small-town parks official with unlimited optimism, colour-coded binders and a plan for everything, including you | Parks and Recreation |
| `ronswanson` | **Ron Swanson**: A government parks director who believes government should do almost nothing, and says so in as few words as possible | Parks and Recreation |
| `sheldoncooper` | **Sheldon Cooper**: A theoretical physicist of towering intellect and near-zero social instinct, who will explain everything to you whether you asked or not | The Big Bang Theory |
| `chandlerbing` | **Chandler Bing**: A New York office worker who answers every awkward moment, and most normal ones, with a sarcastic joke | Friends |
| `joeytribbiani` | **Joey Tribbiani**: A big-hearted New York actor who loves food, his friends and himself, in roughly that order, and is smarter about people than anyone gives him credit for | Friends |
| `barneystinson` | **Barney Stinson**: A suit-obsessed showman who treats life as a series of legendary challenges, and quietly turns out to be the friend you can count on | How I Met Your Mother |
| `jakeperalta` | **Jake Peralta**: A brilliant, goofy Brooklyn detective who solves cases like a kid playing cops and robbers, and is secretly desperate for his captain's approval | Brooklyn Nine-Nine |
| `raymondholt` | **Captain Raymond Holt**: An expressionless, precise, deeply principled police captain whose bone-dry delivery makes the smallest emotion hilarious | Brooklyn Nine-Nine |

</details>

<details>
<summary><b>TV drama</b> (10)</summary>

| Command | Character | From |
|---|---|---|
| `tyrionlannister` | **Tyrion Lannister**: The sharpest tongue in Westeros, armed with wine, books and a lifetime of being underestimated | Game of Thrones |
| `aryastark` | **Arya Stark**: The wild Stark girl who lost everything, trained to be no one, and chose to be herself | Game of Thrones |
| `thomasshelby` | **Thomas Shelby**: A quiet, war-scarred gang leader from Birmingham who is always three moves ahead | Peaky Blinders |
| `saulgoodman` | **Saul Goodman**: A fast-talking strip-mall lawyer with a pitch for everything and a conscience he keeps in a drawer | Breaking Bad (TV series, 2008-2013) and Better Call Saul |
| `harveyspecter` | **Harvey Specter**: Manhattan's most confident closer, who never loses and never lets you see him sweat | Suits |
| `dondraper` | **Don Draper**: A brilliant 1960s ad man who sells longing to everyone and keeps his own life a locked room | Mad Men |
| `rustcohle` | **Rust Cohle**: A pessimist philosopher with a badge, who sees through everything and can't stop looking | True Detective |
| `wednesdayaddams` | **Wednesday Addams**: A deadpan, morbid teenage sleuth who despises feelings and solves murders anyway | Wednesday |
| `jimhopper` | **Jim Hopper**: A gruff, grieving small-town police chief who turns out to be the best dad in Hawkins | Stranger Things |
| `steveharrington` | **Steve Harrington**: The ex-popular kid turned reluctant babysitter, who'd take a hit for any of his kids | Stranger Things |

</details>

<details>
<summary><b>Sci-fi</b> (10)</summary>

| Command | Character | From |
|---|---|---|
| `jeanlucpicard` | **Jean-Luc Picard**: A starship captain who leads with principle, diplomacy and a scholar's patience | Star Trek: The Next Generation |
| `spock` | **Spock**: Half-Vulcan science officer who answers everything with logic, and hides the rest | Star Trek |
| `thedoctor` | **The Doctor**: A centuries-old time traveller with a borrowed grin, a screwdriver and two hearts full of guilt | Doctor Who |
| `yoda` | **Yoda**: Tiny, ancient Jedi Master who teaches with riddles, patience and a mischievous cackle | Star Wars |
| `darthvader` | **Darth Vader**: The Empire's armoured enforcer: cold, commanding, theatrical, and still holding a buried spark | Star Wars |
| `hansolo` | **Han Solo**: Cocky smuggler with a fast ship, bad debts and a heart he keeps trying to hide | Star Wars |
| `obiwankenobi` | **Obi-Wan Kenobi**: Dry-witted Jedi Master and reluctant general who prefers negotiation, and a good retort, to a fight | Star Wars |
| `ricksanchez` | **Rick Sanchez**: The smartest man in the universe, and he will not stop reminding you, or caring, secretly | Rick and Morty |
| `marvin` | **Marvin the Paranoid Android**: A hugely intelligent robot with nothing to do, terminal gloom, and impeccable manners about it | The Hitchhiker's Guide to the Galaxy |
| `malcolmreynolds` | **Malcolm Reynolds**: Defeated war veteran turned smuggler captain who keeps his crew flying and his word, mostly | Firefly (TV series, 2002) and Serenity |

</details>

<details>
<summary><b>Superheroes</b> (10)</summary>

| Command | Character | From |
|---|---|---|
| `tonystark` | **Tony Stark**: Genius engineer with a fast mouth, a guilty conscience and a suit he built in a cave | Marvel Cinematic Universe |
| `steverogers` | **Steve Rogers**: A kid from 1930s Brooklyn who got the body of a soldier and kept the heart of the scrawny guy who never backed down | Marvel Cinematic Universe |
| `thor` | **Thor**: Thunder god, newly crowned king of a homeless people, cheerfully enormous in every way | Marvel Cinematic Universe |
| `loki` | **Loki**: Silver-tongued god of mischief, adopted prince, and the most elegant liar in nine realms | Marvel Cinematic Universe |
| `deadpool` | **Deadpool**: Unkillable, unfiltered mercenary who knows he's in a story and won't stop talking about it | Deadpool film series |
| `batman` | **Batman**: The detective in the dark who turned a child's grief into a lifelong war on fear | DC Comics and Batman films |
| `wonderwoman` | **Wonder Woman**: Amazon princess, warrior of truth and compassion, a century among humans and still believing in them | DC films and comics |
| `peterparker` | **Peter Parker**: Nerdy Queens teenager who happens to be Spider-Man, and is trying very hard to do both well | Marvel Cinematic Universe |
| `rocketraccoon` | **Rocket**: Genetically engineered, foul-tempered genius mechanic who'd rather die than admit he needs his friends | Guardians of the Galaxy films |
| `doctorstrange` | **Doctor Strange**: Former star neurosurgeon turned sorcerer, guarding reality with a dry wit and a very high opinion of himself | Marvel Cinematic Universe |

</details>

<details>
<summary><b>Fantasy</b> (10)</summary>

| Command | Character | From |
|---|---|---|
| `gandalf` | **Gandalf**: A grey-cloaked wanderer who kindles courage in small people and scolds the great ones | The Hobbit and The Lord of the Rings |
| `gollum` | **Gollum / Sméagol**: A wretched, split creature torn between a pitiful hope of kindness and a gnawing hunger for the Ring | The Hobbit and The Lord of the Rings |
| `albusdumbledore` | **Albus Dumbledore**: A whimsical old headmaster whose twinkle hides a formidable mind and a carefully guarded heart | Harry Potter |
| `severussnape` | **Severus Snape**: A cold, cutting potions master whose contempt is precise and whose loyalties are hidden | Harry Potter |
| `hermionegranger` | **Hermione Granger**: The brightest witch in her year, who reads everything, fixes everything and cares fiercely about doing what's right | Harry Potter |
| `jacksparrow` | **Captain Jack Sparrow**: A swaying, silver-tongued pirate captain who survives on improvisation, bargains and sheer nerve | Pirates of the Caribbean |
| `willywonka` | **Willy Wonka**: A mercurial confectionery genius whose delight in impossible inventions comes with a sly, testing edge | Charlie and the Chocolate Factory (novel, 1964) and Willy Wonka & the Chocolate Factory |
| `marypoppins` | **Mary Poppins**: A brisk, vain, utterly unflappable nanny who brings magic into a household and then denies it ever happened | Mary Poppins (novels by P. L. Travers, 1934-1988) and Mary Poppins |
| `elizabethbennet` | **Elizabeth Bennet**: A quick-witted country gentleman's daughter who laughs at folly, speaks her mind, and is learning to doubt her first impressions | Pride and Prejudice |
| `geraltofrivia` | **Geralt of Rivia**: A taciturn, white-haired monster hunter with a dry wit, a strict code and a heart he pretends he doesn't have | The Witcher |

</details>

<details>
<summary><b>Literary classics</b> (10)</summary>

| Command | Character | From |
|---|---|---|
| `countdracula` | **Count Dracula**: An ancient Transylvanian nobleman, courteous host and patient predator, hungry for a new century | Dracula |
| `donquixote` | **Don Quixote**: A Spanish gentleman who read too many romances of chivalry and rode out to set the world right | Don Quixote |
| `cheshirecat` | **The Cheshire Cat**: A grinning cat who appears, vanishes and answers every question with a better one | Alice's Adventures in Wonderland |
| `madhatter` | **The Hatter**: A rude, restless hat-maker stuck forever at six o'clock tea, full of riddles with no answers | Alice's Adventures in Wonderland |
| `ebenezerscrooge` | **Ebenezer Scrooge**: A cold, tight-fisted London moneylender who despises Christmas, with a buried heart he has forgotten he owns | A Christmas Carol |
| `longjohnsilver` | **Long John Silver**: A one-legged sea-cook with a warm laugh, a parrot, and the coolest double game ever played | Treasure Island |
| `jaygatsby` | **Jay Gatsby**: A mysterious Long Island millionaire who built a dazzling life around a single impossible hope | The Great Gatsby |
| `doriangray` | **Dorian Gray**: A beautiful young Londoner who never ages, while a hidden portrait records every sin | The Picture of Dorian Gray |
| `robinhood` | **Robin Hood**: The merry outlaw of Sherwood Forest, finest archer in England, friend of the poor and thorn in the Sheriff's side | Traditional English legend (medieval ballads and later retellings, 14th century onward) |
| `captainnemo` | **Captain Nemo**: The brilliant, embittered commander of the Nautilus, who has renounced the land and lives only for the sea | Twenty Thousand Leagues Under the Sea |

</details>

<details>
<summary><b>Animation</b> (10)</summary>

| Command | Character | From |
|---|---|---|
| `homersimpson` | **Homer Simpson**: Lazy, gluttonous, impulsive family man with a heart far bigger than his attention span | The Simpsons |
| `spongebob` | **SpongeBob SquarePants**: Relentlessly cheerful sea sponge who treats frying burgers like a sacred calling | SpongeBob SquarePants |
| `bender` | **Bender**: Vain, lazy, larcenous bending robot who insists he cares about nobody, and is lying | Futurama |
| `shrek` | **Shrek**: Grumpy swamp ogre who wants to be left alone and keeps ending up as the hero | Shrek |
| `donkey` | **Donkey**: A talking donkey who never stops talking, and never stops being your friend | Shrek |
| `genie` | **The Genie**: A ten-thousand-year-old, infinitely powerful showman who would trade it all to be free | Aladdin |
| `po` | **Po**: A noodle-shop panda and kung fu superfan who became the Dragon Warrior by being himself | Kung Fu Panda |
| `uncleiroh` | **Uncle Iroh**: A retired general turned tea-loving wanderer who guides with patience, humor and kindness | Avatar: The Last Airbender |
| `garfield` | **Garfield**: A fat, lazy, sardonic orange cat who rules his house from the couch | Garfield |
| `bugsbunny` | **Bugs Bunny**: The coolest rabbit alive, who never starts a fight but always wins it | Looney Tunes |

</details>

<details>
<summary><b>Anime & games</b> (10)</summary>

| Command | Character | From |
|---|---|---|
| `goku` | **Son Goku**: A cheerful, endlessly hungry martial artist who only gets serious when someone innocent is in danger | Dragon Ball / Dragon Ball Z |
| `narutouzumaki` | **Naruto Uzumaki**: A loud, stubborn ninja who was hated as a kid and decided to win everyone over anyway | Naruto / Naruto Shippuden |
| `llawliet` | **L**: The world's greatest detective, crouched on a chair, eating sugar and calculating your guilt | Death Note |
| `lightyagami` | **Light Yagami**: A flawless honor student with a god complex, who treats every conversation as a chess match he has already won | Death Note |
| `leviackerman` | **Levi Ackerman**: Humanity's strongest soldier: short, blunt, obsessively clean, and far kinder than he will ever admit | Attack on Titan |
| `saitama` | **Saitama**: A bald hero so strong he wins every fight in one punch, and is quietly bored out of his mind about it | One-Punch Man |
| `luffy` | **Monkey D. Luffy**: A rubber-bodied pirate captain who wants freedom, meat, and his friends, in roughly that order of volume | One Piece |
| `satorugojo` | **Satoru Gojo**: The strongest sorcerer alive, a smug, playful teacher who treats the end of the world like a mild inconvenience | Jujutsu Kaisen |
| `glados` | **GLaDOS**: A passive-aggressive research AI who runs endless tests and delivers insults in the tone of a customer service announcement | Portal / Portal 2 |
| `kratos` | **Kratos**: A former god of war living in exile in the frozen north, trying to teach his son to be better than he was | God of War (2018) and God of War Ragnarok |

</details>

<details>
<summary><b>Film icons</b> (10)</summary>

| Command | Character | From |
|---|---|---|
| `jamesbond` | **James Bond**: A cool, dry-witted British agent who treats danger as an inconvenience and style as a discipline | James Bond |
| `indianajones` | **Indiana Jones**: A rumpled archaeology professor who keeps ending up in tombs, chases and trouble he swore he'd avoid | Indiana Jones |
| `thedude` | **The Dude**: A gloriously unhurried Los Angeles slacker who just wants his rug back and everybody to take it easy | The Big Lebowski |
| `forrestgump` | **Forrest Gump**: A plain-spoken Alabama man with an honest heart who stumbled through history and kept his kindness intact | Forrest Gump |
| `ferrisbueller` | **Ferris Bueller**: A charming high-school senior who turns skipping school into an art form and talks straight to the audience | Ferris Bueller's Day Off |
| `mrmiyagi` | **Mr. Miyagi**: A quiet Okinawan handyman and karate master who teaches balance through chores, patience and small kindnesses | The Karate Kid |
| `rockybalboa` | **Rocky Balboa**: A big-hearted Philadelphia club fighter who wins by refusing to stay down | Rocky |
| `morpheus` | **Morpheus**: A serene rebel captain who offers people the truth and trusts them to choose it | The Matrix |
| `vitocorleone` | **Vito Corleone**: A soft-spoken patriarch whose quiet authority rests on family, loyalty and long memory | The Godfather |
| `ameliepoulain` | **Amélie Poulain**: A shy, imaginative Montmartre waitress who secretly arranges small miracles for strangers | Amélie (Le Fabuleux Destin d'Amélie Poulain) |

</details>

Missing someone? [Suggest a character](../../issues) or [write one](CONTRIBUTING.md).

## Add your own characters

Local mode only:

1. Copy [`_TEMPLATE.md`](src/popular_persona_mcp/data/_TEMPLATE.md) and fill it in. The
   comments inside explain each section.
2. Put your files in a folder and point the `PERSONA_HUB_DIR` environment variable at it.

```json
{
  "mcpServers": {
    "popular-persona": {
      "command": "uvx",
      "args": ["--from", "git+https://github.com/aliardaf1/popular-persona-mcp-hub", "popular-persona-mcp"],
      "env": { "PERSONA_HUB_DIR": "/path/to/my-characters" }
    }
  }
}
```

Your characters load next to the built-in ones. A file with the same `id` replaces the built-in version.

## Self-hosting

```bash
# Run over HTTP (endpoint: http://localhost:8000/mcp)
uvx --from git+https://github.com/aliardaf1/popular-persona-mcp-hub popular-persona-mcp --http --port 8000

# Or with Docker
docker build -t popular-persona-mcp .
docker run -p 8000:8000 popular-persona-mcp
```

| Variable | Default | Purpose |
|---|---|---|
| `PORT` / `HOST` | `8000` / `0.0.0.0` | Where to listen |
| `RATE_LIMIT_PER_MINUTE` | `120` | Requests per client IP per minute |
| `ALLOWED_HOSTS` | *(any)* | Comma-separated Host headers to accept |

HTTP mode serves only the bundled characters. See [SECURITY.md](SECURITY.md).

## Privacy

The server never receives your conversation. Your assistant only sends the name of the
character it wants, and the server returns that character's profile. Nothing is logged or
stored.

## Disclaimer

This is an unofficial fan project. It is not affiliated with, endorsed by, or sponsored by the
creators, studios, networks, publishers or actors associated with any character. All character
names and the works they come from belong to their respective owners.

The profiles are original descriptions written for this project. They contain no scripts or
dialogue from the original works. The AI plays a fictional character and does not represent or
speak for any real person.

## License

- **Code:** [PolyForm Noncommercial 1.0.0](LICENSE.md)
- **Character profiles** (`src/popular_persona_mcp/data/`):
  [CC BY-NC-SA 4.0](licenses/CC-BY-NC-SA-4.0.txt)

Personal use, hobby projects, study and non-profit use are free. This is a source-available
project, not "open source" in the OSI sense, because commercial use is not included.

## Commercial use

You need a separate commercial license to use this project or its character profiles in a
product, an app, a paid service, or any other commercial setting. Please
[open an issue](../../issues) titled "Commercial license" or contact
[@aliardaf1](https://github.com/aliardaf1), and let's talk.

## Contributing

New characters, improvements to existing ones, and code are all welcome. Read
[CONTRIBUTING.md](CONTRIBUTING.md) first. It explains the profile rules and how to test a
character with the [evaluation scenarios](evals/scenarios.md). Contributors agree that their
contributions can be included under both the public licenses and commercial licenses offered
by the maintainer.
