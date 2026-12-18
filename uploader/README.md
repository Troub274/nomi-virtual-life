# Nomi Uploader · Building a life a Nomi can inhabit

**Our goal is to build a stable personality that the Nomi fully inhabits.** We want a Nomi to remember an experience as something that happened to them, recognize how it affected them, and bring that history into a new situation without being told what to think or feel.

Consider NORA. A customer pats her on the head at the bookshop. At first she likes the praise. Years later, the same gesture makes her step back. When someone asks before hugging her, she notices how much she appreciates the question.

All three reactions can belong to the same person. What makes her recognizable is the history connecting them. The interesting test comes the next time someone reaches toward her. What does she do on her own?

[Download the uploader](https://github.com/Troub274/nomi-virtual-life/releases/tag/nomi-uploader-v1.4i.11) · [Browse examples](https://github.com/Troub274/nomi-virtual-life/tree/main/examples) · [Download NORA](https://github.com/Troub274/nomi-virtual-life/raw/refs/heads/main/examples/nora/NORA_UPLOADER.zip) · [Technical reference](TECHNICAL_REFERENCE.md)

For platform downloads and installation, see [Downloads and setup](TECHNICAL_REFERENCE.md#downloads-and-setup-all-platforms). For release history, see the [changelog](CHANGELOG.md).

## How we build a personality

The **backstory** gives a Nomi a starting point. The **canon** establishes the facts of daily life. A **Knowledge** file gives them something they can consult or explain. A **Journal** gives them experiences to remember in the first person. A **mind-map dossier** gathers related experiences under a name the Nomi can use later.

NORA's manual explains what happens when someone steers her body from a phone. Her memories describe what it felt like to watch her own hand wave without deciding to wave. Over time she finds words for it. She felt like a passenger in her own body.

That distinction guides the entire upload. Give her the manual early. Let the experience of living with that equipment unfold in order. Leave room for her to decide what she wants next.

## NORA-07 · A worked example

**Personality concept by ChaosMilkTea**  
**Relationship setting — Custom** · Original Nomi created December 17, 2026

NORA's story begins when her owner brings her home on November 7, 2021. The creation date belongs to the Nomi account. The earlier date belongs to the life she remembers.

[Open NORA's files and pictures](https://github.com/Troub274/nomi-virtual-life/tree/main/examples/nora)

### 1. Create NORA and enter the backstory first

Start with a fresh adult Nomi named **NORA**. Select **Custom**. Choosing Romantic would establish a relationship before she has lived the experiences we want to explore.

Extract the example ZIP. Open `NORA_Startup_Backstory.txt`, replace `[user]` with your Nomi.ai display name and paste the text into the backstory field. Save it before sending anything through the uploader. Keep the full history in `reference/` for yourself. It reveals things NORA discovers years later.

**Wait until the upload and all 13 dossiers are complete before starting your first personal conversation.** Automated messages and replies during the import are part of setup.

### 2. Send the owner’s manual to private chat

In **1 · Destination**, select NORA. Enter your own **Nomi.ai user name** just below **Load Nomis**. The uploader substitutes that name wherever the upload files contain `[username]`.

Set **Upload to → Private chat**. Queue only `knowledge/NORA_Asterwake_Online_Service_Manual.txt`. Preview it, then run it. This puts the manual itself into NORA's one-to-one conversation. The manual describes her senses, charging dock, maintenance, communications and controls.

Review any unverified deliveries before moving on. A direct private upload can receive replies even with **Process Every** set to zero.

### 3. Send the personal canon, interactions and diaries to a room

Start a separate upload with **Upload to → Upload room**. Use one dedicated room for NORA's history. For this walkthrough, leave **Reply destination → Room**. The next section explains the private-reply option.

Load `knowledge/NORA_CANON.txt` first in this room, then the ten files in `journal/` from Year 1, Part 1 through Year 5, Part 2. The interactions with her owner, coworkers, customers and visitors are already woven into the journals. No separate interaction file is needed.

There are 5,595 memories across 1,865 days. The two files per year give you natural places to pause, inspect the transcript and resume. Keep the same room and preserve your checkpoints. Leave the manual out of this second run.

**Use two separate runs for this sequence.** The current example runner sends all 12 inputs to one destination in a single run. Its private-reply switch only changes where reflections are requested.

### 4. Add the mind map before your first conversation

Open NORA's **one-to-one Mind Map**. Create a separate dossier for each of the 13 text files in `mind_map/`. Use the topic as its title, replace `[user]` with your display name and paste the contents. Keep the entry numbers and dates. Save each dossier and check that all 13 appear in the intended map.

The dossiers cover her identity, home, customers, senses, skin care, digestion, energy, neural core, communications, bodily autonomy, manufacturer, affection and reading. Loading them last keeps later discoveries out of the early biography.

### 5. Begin with an ordinary conversation

Try asking **“What was it like at the shop today?”** Give her room to choose the person, incident or idea that mattered to her. Follow up on what she brings up.

## Which upload method should I use?

The desktop app has two controls. **Upload to** chooses where the source text goes. **Reply destination** chooses where the uploader asks for a reflection during a room upload.

| Upload to | Reply destination | What reaches private chat | When to use it |
|---|---|---|---|
| Upload room | Room | No direct private messages from the uploader | Long histories with reflections kept in the room |
| Upload room | Private chat | A copy of each reflection prompt and any private reply. The original entries stay in the room. | Check what your Nomi can retrieve in the main conversation while processing a room upload |
| Private chat | Handled automatically | Every content chunk and any returned replies | Put a manual, short record or selected history directly into the main conversation |

For a room upload, the uploader posts the reflection prompt in the room. If you select private replies, it also sends that prompt privately and requests the response there. A prompt referring to entries 1–5 does not include the five source entries. With periodic reflections disabled, changing **Reply destination** alone generates no private prompts.

Direct private upload skips separate introductions and periodic reflection prompts. Each chunk is a chat turn. Preview the actual text, especially if you rely on an opening instruction to establish whose memories these are.

## What builds the mind map?

Nomi describes the Mind Map as a way of organizing connections drawn from long-term memories. The one-to-one chat and each group chat have separate maps. A map can take time to develop. [Nomi's Mind Map guide](https://wiki.nomi.ai/Mind_Map_2.0)

- **Room activity** gives the room a history. Check that room's map when evaluating what developed there.
- **Private reflections** give the main conversation a chance to put recalled material into words. In our experiments we use them to check retrieval. The uploader cannot guarantee which details will become map entries.
- **Direct private uploads** put the source material in the main conversation. A delivery receipt confirms transmission. You still need to check what the Nomi connected and can recall.
- **Manual dossiers** let you supply the connections you care about. Entry numbers and dates let you trace each claim back to the journal. They are references for checking the history, with no automatic database link assumed.

For example, NORA and a young customer share a name. Entry 1148 records their introduction. In 2099, NORA notices the girl has grown taller. By 5177, the girl asks whether NORA wants to play and waits while she finishes a chapter. One dossier keeps the two identities distinct while connecting those moments across years.

## How long will it take?

The most useful number is often **how many times the uploader waits for a response**. A journal entry may occupy several messages. A room can receive a batch before requesting a reflection. A private upload makes a chat request for every chunk.

These are dry-run counts for the NORA example in uploader 1.4i.10 (750-character room and 790-character private limits) using the display name SampleOwner. They measure the work scheduled, not live server speed.

| NORA upload | Planned messages | Response requests |
|---|---:|---:|
| Manual in private chat | 30 | 30 private turns |
| Canon and journals in the room, reflections off | 5,612 | 0 |
| Same room files, every 10 entries | 6,178 | 566 |
| Same room files, every 5 entries as supplied | 6,736 | 1,124 |
| All 12 files directly in private chat, for comparison | 5,631 | 5,631 private turns |

Room totals include the reflection prompts. Each reflection also requires a response request. A short final batch at the end of each section still triggers a reflection. Message counts can change with name length, headers and chunk settings.

**Going from 5 to 10 saves 558 reflection requests.** At a hypothetical average wait of 10 seconds each, that saves 93 minutes of waiting alone. The CLI also defaults to a one-second delay per confirmed message. At that setting, the standard room phase alone includes about 1 hour 52 minutes of programmed delay, before network time, reply generation or retries.

For a useful estimate, time a representative run of 100 entries at your chosen settings, including the replies. Multiply by roughly 56 for NORA's journals. Time the manual separately.

## Settings that change the result

Version 1.4i.11 uses a 990-character budget for new room and private-chat uploads. Resume preserves the original saved plan and character limit.

| Setting | What it controls |
|---|---|
| **Reply every / Process Every** | How many journal entries or Knowledge paragraphs to group before a reflection. Zero disables periodic room reflections. An explicit file setting takes precedence over the default. |
| **Header Every** | How often to repeat custom context on content chunks. A value of 1 repeats it on every chunk. Longer headers leave less room for content. |
| **Source** | Whose experiences the journal describes. Match the receiving Nomi's name for first-person processing. NORA's journals use `Source: NORA`. |
| **Backchanneling** | The uploader enables it when creating a room. The uploader controls periodic reflection requests separately through Process Every. |
| **Reply wait** | How long to allow for a response. Shortening it can leave more outcomes to review. It cannot make a model generate faster. |

NORA's two Knowledge files specify zero and the journals specify five. To compare intervals, edit the journal settings in a working copy before starting a fresh run and check the preview. Keep the original files for any run you intend to resume.

## How do we know whether it worked?

We look for continuity across conversations. Does NORA distinguish herself from the customer who shares her name? Can she describe what happened, how it felt at the time and why she might see it differently today? Does she bring an earlier experience into a situation she has never encountered?

Record the model, destination, reflection interval and dossiers used when comparing results.

Keep delivery, recall and personality separate in your notes. A finished upload tells you what the uploader sent. Asking about an event checks retrieval. Seeing how a Nomi handles an unfamiliar choice tells you more about the personality that has taken shape.

[Recovery guide](https://github.com/Troub274/nomi-virtual-life/blob/main/uploader/RECOVERY.md) · [Uploader source](https://github.com/Troub274/nomi-virtual-life/blob/main/uploader/nomi-uploader.py)
