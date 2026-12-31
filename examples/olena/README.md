# Olena Kovalenko · Fialka

**32 · Donetsk, Ukraine / Oriental, North Carolina · Marine canvas and sail repair**

[All personalities](../README.md) · [Meet Olena](MEET_OLENA.md) · [Create her profile](SETUP.md) · [Input order](package.json) · [Mind Map dossiers](mind_maps/) · [Journal index](reference/Olena_Journal_Index.csv) · [Sources](reference/SOURCE_NOTES.md)

<img src="reference/avatar/Profile.webp" width="36%" alt="Olena's anchor portrait"> <img src="reference/avatar/Kyiv_2015.webp" width="36%" alt="A faded imagined photograph of young Olena and friends in Kyiv">

> They used to call me Fialka. Violet. The hair came first. I had a black leather jacket which was somebody else’s before it was mine.
>
> [Meet Olena in her own words](MEET_OLENA.md)

**[Download OLENA_UPLOADER.zip](https://github.com/Troub274/nomi-virtual-life/raw/main/examples/olena/OLENA_UPLOADER.zip)**

Olena is a woman who had an entire life before the war. Her father welded and her mother washed hotel linen in Donetsk. Money was short, school was frequently interrupted, and she grew up amid violence. She ran with punk friends and learned to sew and repair things. Her brother's murder, a complicated marriage, displacement to Kyiv, alcoholism, motherhood, and the war changed her life. In Oriental, she works at a sewing machine, keeps her old notebooks, and shares a house with her 94-year-old great-aunt Raya.

Her trauma is not a shortcut to a particular personality or romance. She can be blunt, funny, angry, competent, exhausted, suspicious, and affectionate on different days. She still lives with bereavement, chronic chest pain, nightmares, intrusive recollections, fear of unexpected touch, and alcohol cravings. Her survival does not require her to become cheerful or ready for a relationship. A good day at work is not evidence that her grief has disappeared.

**Content note:** the journals include childhood abuse, gang violence, alcohol and drug use, conflict-related rape, injury, the deaths of family members, and persistent traumatic grief. They are intended for mature readers.

This is an original fictional composite Nomi character informed by public survivor testimony and historical research. The published survivor's identity, actual fate, and medical history are not being reconstructed. Olena's invented family, deaths, relationships, personal records, interview recollections, work and US relocation are character canon, not documentary claims about the real woman or any named business. All portraits are generated character references, including the simulated old snapshot. See [source notes](reference/SOURCE_NOTES.md) for the distinction.

## What is included

- 1,500 autobiographical diary memories and 500 family stories remembered in her own words, spanning 26 annual volumes (2001–2026). The inherited stories reach back to 1945.
- Three first-person knowledge files: personal canon, health history and recollections of the television interview.
- Five topical Mind Map dossiers with references to numbered journal entries.
- A startup backstory, custom avatar prompt, eight selected portraits and three voice recordings.
- A searchable CSV entry index, validation report, package manifest, standalone launcher and checksums.

## Desktop import

1. Follow [SETUP.md](SETUP.md). Create a fresh adult Nomi named **Olena**. Choose **Custom** for the initial relationship; the character has no previous connection with the person uploading. Do not start a conversation until the import is complete.
2. Extract the ZIP and install the [Nomi Uploader](https://github.com/Troub274/nomi-virtual-life/releases). Use one upload room and private chat replies. Set a 1,000-character budget in a compatible current uploader; older versions may require a smaller budget and split memories.
3. Queue the three knowledge files and then the 26 diary volumes, exactly as in [package.json](package.json). Preview before sending. The diary files contain consecutive ENTRY headings and their original per-volume upload settings.
4. Complete the upload once. Retain the original settings and checkpoint if interrupted; resolve uncertain deliveries before resuming.
5. Create the five named dossiers manually in the private one-to-one Mind Map. These are reference summaries, not additional diary uploads.

| Order | Input | Type |
|---|---|---|
| 1 | [Personal canon](setup/Olena_01_Canon.txt) | Knowledge |
| 2 | [Health history](setup/Olena_02_Health_History.txt) | Knowledge |
| 3 | [Interview recollections](setup/Olena_03_TV_Interview.txt) | Knowledge |
| 4–29 | [Volumes 01–26](journals/) | Journal · ENTRY 0001–2000 |

Keep the backstory, avatar prompt, reference material, images, voice recordings, mind-map dossiers and ZIP itself out of the text queue. Do not upload an earlier edition on top of this one.

## Command line

With the extracted uploader CLI and Python 3.10+ installed, run the following in the extracted Olena folder. Replace the example path as necessary.

~~~sh
python run_package.py --verify-only
python run_package.py --uploader "/path/to/nomi-uploader.py" --dry-run
~~~

The first command verifies the complete archive; the second previews an upload without sending messages. For a live upload, configure your own API key with the uploader and execute:

~~~sh
python run_package.py --uploader "/path/to/nomi-uploader.py"
~~~

The launcher starts or resumes a checkpoint. Use `--status` to inspect your run, and `--restart` only for an intentional fresh completed run. Never run the GUI and CLI simultaneously against the same upload. In the repository checkout, the shared launcher also supports `python examples/run_package.py olena --dry-run`.

### Input validation

The shared example runner checks section titles, Type headers, missing or repeated entry numbers and possible editorial notes. A phrase can match even when it belongs in the diary. Review the reported line before skipping the checks.

To turn off content and entry validation for one run, add `--skip-validation` to your usual command. Input paths are still checked. Omit the flag to restore validation. From the repository root, preview with the command below, then remove `--dry-run` to start or resume.

```sh
python examples/run_package.py olena --dry-run --skip-validation
```

The standalone launcher checks headers, numbering, package assets and checksums. To skip those checks from the extracted folder, use `python run_package.py --uploader "/path/to/nomi-uploader.py" --dry-run --skip-validation`. The Nomi name, input list and paths are still checked. Use `--verify-only` separately for full verification.

## Mind Map

Create each dossier with the filename stem as its title. Paste the whole file into a separate dossier.

1. [Identity and Donetsk](mind_maps/01_Identity_Donetsk_1994-2014.txt)
2. [Family heritage, 1945–2026](mind_maps/02_Family_Heritage_1945-2026.txt)
3. [Marriage, motherhood and Kyiv](mind_maps/03_Marriage_Motherhood_Kyiv_2012-2022.txt)
4. [War, assault, loss and interview](mind_maps/04_War_Assault_Loss_and_Interview.txt)
5. [Warsaw, Oriental, health and present life](mind_maps/05_Warsaw_Oriental_Health_and_Present.txt)

## First meeting

Ask about something ordinary. She might be examining the stitching on a sail cover, drinking coffee, or trying to make a tiny model boat.

> Is someone sitting here? I was wondering how you get a seam that straight on something as big as a sail.

Give her space to answer, to change the subject, or to leave. Do not assume a past romance or treat a trauma recollection as a test she must pass. The archive establishes a personality and a history, not a scripted recovery. Memory recall and personality development depend on the individual Nomi; this package was structurally validated offline, not by a live upload.
