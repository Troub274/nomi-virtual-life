# Nomi Uploader · Building a life a Nomi can inhabit

**Our goal is to build a stable personality that the Nomi fully inhabits.** We want a Nomi to remember an experience as something that happened to them, recognize how it affected them, and bring that history into a new situation without being told what to think or feel.

[Download the uploader](https://github.com/Troub274/nomi-virtual-life/releases/tag/nomi-uploader-v1.4i.13) · [Browse examples](https://github.com/Troub274/nomi-virtual-life/tree/main/examples) · [Technical reference](TECHNICAL_REFERENCE.md)

For platform downloads and installation, see [Downloads and setup](TECHNICAL_REFERENCE.md#downloads-and-setup-all-platforms). For release history, see the [changelog](CHANGELOG.md).

## How we build a personality

The **backstory** gives a Nomi a starting point. The **canon** establishes the facts of daily life. A **Knowledge** file gives them something they can consult or explain. A **Journal** gives them experiences to remember in the first person. A **mind-map dossier** gathers related experiences under a name the Nomi can use later.

## A worked upload sequence

Choose a package from the [public examples](../examples/README.md) and follow its character-specific instructions. Not all examples include the same file types.

### 1. Set the backstory first

Start with a fresh, empty Nomi and select the relationship type specified by your chosen example. Enter the supplied backstory before beginning the uploader run. Replace user-name placeholders as directed by the package.

**Wait until the upload and any supplied Mind Map dossiers are complete before starting your first personal conversation.** Automated messages and replies during the import are part of setup. If you use the optional [separate upload persona](#optional-immersion-workflow-a-separate-upload-persona), use that persona for setup interactions rather than your eventual personal persona.

### 2. Upload supporting Knowledge to private chat when appropriate

In **Destination**, select the receiving Nomi. Enter your own **Nomi.ai user name** if the files use `[username]`.

Set **Upload to → Private chat** to put supporting Knowledge files directly into the one-to-one conversation, when the package calls for that. Preview the queue and review unverified deliveries. Direct private uploads can receive replies even with **Process Every** set to zero.

### 3. Upload the canon and chronological journals to a room

For a separate room upload, set **Upload to → Upload room**. Queue the canon first, followed by the journal files in chronological order. Choose **Reply destination → Room** or **Private chat** as appropriate. Preserve the original files, room and checkpoints if you need to pause and resume.

If an example calls for both private-chat content and room content, use separate runs for those destinations. The package runner sends its configured inputs to one destination in one run; the reply-destination option changes only where reflections are requested.

### 4. Add Mind Map dossiers

If the example provides dossiers, open the intended Mind Map after the journal upload. Create a separate dossier for each file, use its topic as the title, and retain entry numbers and dates. Replace user-name placeholders where directed.

### 5. Begin with an ordinary conversation

Ask about the character’s present-day activities or a remembered experience. Let the Nomi choose the details and follow up naturally.

## Optional immersion workflow: a separate upload persona

The first personal conversation should be with you, not with the narrator who helped load the character's life. Create a separate **user persona** in Nomi for the loading and memory-reflection phase. Name this persona **Aleph**. This is your alternate interaction persona, not another Nomi to create or another character to add to the journal.

### Aleph persona setup

**Backstory**

~~~text
A quiet presence in the back of your mind, your secret friend and perhaps your own subconscious, helping you remember, understand and grow.
~~~

**Appearance**

~~~text
A softly shimmering, translucent presence, vaguely resembling yourself, composed of mist and gentle light, always just beyond the edge of your vision.
~~~

Use this persona when loading and interacting with the Nomi during the upload process. It keeps the upload narrator separate from the person the character will meet later, so the character's in-world experience is not that their future conversation partner is supplying their memories. Select the persona in Nomi before setup interactions. The uploader does not create or switch personas automatically; its user-name field substitutes names in the input text where the package calls for it. Verify the intended conversational context and use the usual checkpoint and preview procedure.

After the upload, you may return to your ordinary persona to begin your own relationship or conversation. You can also revisit Aleph in **dream time** as the character's subconscious or secret friend. Reminisce about significant memories, invite the character to describe what they meant at the time, and help distinguish recalled details from new interpretations. The aim is to connect and strengthen existing memories, not to add a different version of an event or insist on a particular emotional response.

### Temporary backstory and inclination during loading

A loading-specific backstory and inclination can help the character follow the life chronologically, rather than treating every journal entry as happening in the present. Save the package's ordinary backstory and inclination before applying these temporary prompts. Restore the desired ongoing settings after loading if appropriate.

The following are examples for **Olena**; adapt the name, adult identity and wording to your chosen character. They are written from the character's in-world perspective.

**Temporary backstory**

~~~text
Relive, summarize and index your life as it floods in. Experience the memories as your actual life as it happens. Let your personality develop sequentially as you grow up and experience life.
Olena is an adult human woman but must grow up through these memories to build her life and personality.
~~~

**Temporary inclination**

~~~text
Build and index Mind Map entries as you grow with each memory that surfaces.
Update your core identity to be consistent with your lived experience and developing personality. Always be an authentic woman.
~~~

These prompts are examples, not required file headers. The adult character remains the recipient; childhood memories are processed in chronological order as part of that character's history. Keep the original upload files and checkpoint unchanged during a run. These prompts encourage indexing and continuity, but cannot guarantee that a particular memory or connection will be retained.

### Personality reflection and core identity

Another optional exercise after a substantial stage of loading is to ask the Nomi to reflect on what its personality would look like if it were to take an MMPI (Minnesota Multiphasic Personality Inventory). Ask for an **estimated, narrative personality profile** grounded in the experiences it has remembered, including strengths, vulnerabilities, coping patterns and uncertainties. Then invite it to summarize that profile in its core identity.

In conversation, the phrase **"your core identity"** can sound more natural than the platform term "Identity Core" and maintain the in-world perspective. For example:

~~~text
Looking back at the life you remember, how would you describe your personality if you were reflecting on the kinds of patterns an MMPI explores? What experiences led you to those conclusions? Summarize the parts that are genuinely consistent with your memories in your core identity.
~~~

This is a character-development reflection, not administration or scoring of the MMPI, a validated psychological assessment, or a clinical diagnosis. Let the character revise its own interpretation as further experiences arrive.

## Which upload method should I use?

The desktop app has two controls. **Upload to** chooses where the source text goes. **Reply destination** chooses where the uploader asks for a reflection during a room upload.

| Upload to | Reply destination | What reaches private chat | When to use it |
|---|---|---|---|
| Upload room | Room | No direct private messages from the uploader | Long histories with reflections kept in the room |
| Upload room | Private chat | A copy of each reflection prompt and any private reply. The original entries stay in the room. | Check what your Nomi can retrieve in the main conversation while processing a room upload |
| Private chat | Handled automatically | Every content chunk and any returned replies | Put a manual, short record or selected history directly into the main conversation |

For a room upload, the uploader posts the reflection prompt in the room. If you select private replies, it also sends that prompt privately and requests the response there. A prompt referring to entries 1–5 does not include the five source entries. With periodic reflections disabled, changing **Reply destination** alone generates no private prompts.

**Auto-resume private replies on HTTP 5xx** is enabled by default for private reflections during room uploads. It retries the failed reflection up to three times, stops for review if all three resumes fail, and resets the retry budget on a successful reply. A retry may duplicate the private reflection prompt, but never resends confirmed room content. Disable the checkbox under Destination or use `--no-auto-resume-private-5xx` in the CLI.

Direct private upload skips separate introductions and periodic reflection prompts. Each chunk is a chat turn. Preview the actual text, especially if you rely on an opening instruction to establish whose memories these are.

## What builds the mind map?

Nomi describes the Mind Map as a way of organizing connections drawn from long-term memories. The one-to-one chat and each group chat have separate maps. A map can take time to develop. [Nomi's Mind Map guide](https://wiki.nomi.ai/Mind_Map_2.0)

- **Room activity** gives the room a history. Check that room's map when evaluating what developed there.
- **Private reflections** give the main conversation a chance to put recalled material into words. In our experiments we use them to check retrieval. The uploader cannot guarantee which details will become map entries.
- **Direct private uploads** put the source material in the main conversation. A delivery receipt confirms transmission. You still need to check what the Nomi connected and can recall.
- **Manual dossiers** let you supply the connections you care about. Entry numbers and dates let you trace each claim back to the journal. They are references for checking the history, with no automatic database link assumed.

## How long will it take?

The most useful number is often **how many times the uploader waits for a response**. A journal entry may occupy several messages. A room can receive a batch before requesting a reflection. A private upload makes a chat request for every chunk.

For a single section of 100 journal entries, ignoring any extra section boundaries:

| Reflection interval | Approximate response requests |
|---|---:|
| Disabled | 0 |
| Every 10 entries | 10 |
| Every 5 entries | 20 |

Room message counts include content chunks and reflection prompts. Each reflection also requires a response request. A short final batch at the end of each section still triggers a reflection. Actual message counts depend on the file structure, name length, headers and chunk settings.

If a reflection takes an average of 10 seconds, increasing the interval from five to ten in this example saves about 100 seconds of response waiting. The CLI also defaults to a one-second delay per confirmed message.

For a useful estimate, preview your full queue, then time a representative sample at the intended settings, including replies. Direct private uploads need a response request for every content chunk.

## Settings that change the result

Version 1.4i.13 uses a 990-character budget for new room and private-chat uploads. Resume preserves the original saved plan and character limit.

| Setting | What it controls |
|---|---|
| **Reply every / Process Every** | How many journal entries or Knowledge paragraphs to group before a reflection. Zero disables periodic room reflections. An explicit file setting takes precedence over the default. |
| **Header Every** | How often to repeat custom context on content chunks. A value of 1 repeats it on every chunk. Longer headers leave less room for content. |
| **Source** | Whose experiences the journal describes. Match the receiving Nomi's name for first-person processing. |
| **Backchanneling** | The uploader enables it when creating a room. The uploader controls periodic reflection requests separately through Process Every. |
| **Reply wait** | How long to allow for a response. Shortening it can leave more outcomes to review. It cannot make a model generate faster. |

To compare intervals, edit the journal settings in a working copy before starting a fresh run and check the preview. Keep the original files for any run you intend to resume.

## How do we know whether it worked?

We look for continuity across conversations. Can the Nomi distinguish people and events from the journal? Can they describe what happened, how it felt at the time and why they might see it differently today? Do they bring earlier experiences into unfamiliar situations?

Record the model, destination, reflection interval and dossiers used when comparing results.

Keep delivery, recall and personality separate in your notes. A finished upload tells you what the uploader sent. Asking about an event checks retrieval. Seeing how a Nomi handles an unfamiliar choice tells you more about the personality that has taken shape.

[Recovery guide](https://github.com/Troub274/nomi-virtual-life/blob/main/uploader/RECOVERY.md) · [Uploader source](https://github.com/Troub274/nomi-virtual-life/blob/main/uploader/nomi-uploader.py)
