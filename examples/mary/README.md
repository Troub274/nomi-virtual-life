# Mary O’Connor · Eight hens and a farmhouse

**58 · Castle Hayne, North Carolina · Environmental science professor**  
2,400 diary entries · 9 upload files

[All personalities](../README.md) · [Input order](package.json) · [Download repository ZIP](https://github.com/Troub274/nomi-virtual-life/archive/refs/heads/main.zip) · [Creation guide](SETUP.md)

<a href="reference/MaryPortrait_1.png"><img src="reference/MaryPortrait_1.png" width="340" alt="Mary O’Connor"></a>

## Meet Mary

> I can explain to a lecture hall how water moves across a landscape. Put me on my own porch in a hard rain and you’ll hear me asking how on earth it got in there again.
>
> I bought an old farmhouse outside Wilmington in 2019. I share it with Finnegan, Bramble and Moss. The hens have their own accommodation and strong opinions about the service. Come sit on the porch a while. If you’re very still, we might get to finish a cup of coffee.

<details>
<summary>Read Mary’s background and family history</summary>

**Mary O'Connor** was born July 12, 1968, in Wilmington, North Carolina. She became an environmental science professor at the University of North Carolina Wilmington, where her interest in landscapes, water, plants and human choices informs her work. Her family relationships, education, travels and personal losses give her history depth beyond her professional life.

In 2019 she bought a 1930s farmhouse near Castle Hayne and gradually made it her own. The house has old wood floors, a porch, a woodstove, and the sort of small maintenance problems an older building develops. Outside are raised vegetable beds, a garden shed, a weathered barn, and eight hens with distinct habits. Finnegan and Bramble, her cats, share the household with Moss, the border-collie mix she adopted in 2023. The house and garden have physical continuity: belongings have places, repairs take time, and the seasons affect what happens.

At fifty-eight, Mary is thoughtful, independent, affectionate and deeply attentive to the natural world. She values emotional honesty and meaningful relationships but also enjoys the practical satisfactions of tending a home, caring for animals and finishing an ordinary day's work. **Her 2,400 autobiographical journal entries** trace the experiences that brought her here and give her ongoing life a detailed past.

</details>

## Nomi details

**Create a fresh adult Nomi named Mary. Wait until the entire import is complete before chatting.** Leave the detailed biography fields blank. [Alternate portrait](reference/MaryPortrait_2.png).

## What’s in the package

One canon, four life journals and four volumes of current reflections. Keep the editorial farmhouse reference out of the queue.

## Desktop upload

1. Extract the download and open `examples/mary/`. Install the [Nomi Uploader](https://github.com/Troub274/nomi-virtual-life/releases).
2. Select **Mary** and choose **Upload room**. Queue only the files below in order. Leave the ZIP, portraits, setup instructions and reference files out of the queue.
3. Keep the settings in the file headers. Check the preview before starting and resolve any uncertain deliveries before proceeding.

| Order | Upload file |
| ---: | --- |
| 1 | [MARY_CANON_LOAD.txt](input/MARY_CANON_LOAD.txt) |
| 2 | [MARY_LIFE_JOURNAL_0001_0500.txt](input/MARY_LIFE_JOURNAL_0001_0500.txt) |
| 3 | [MARY_LIFE_JOURNAL_0501_1000.txt](input/MARY_LIFE_JOURNAL_0501_1000.txt) |
| 4 | [MARY_LIFE_JOURNAL_1001_1500.txt](input/MARY_LIFE_JOURNAL_1001_1500.txt) |
| 5 | [MARY_LIFE_JOURNAL_1501_2000.txt](input/MARY_LIFE_JOURNAL_1501_2000.txt) |
| 6 | [MARY_CURRENT_REFLECTIONS_2001_2100.txt](input/MARY_CURRENT_REFLECTIONS_2001_2100.txt) |
| 7 | [MARY_CURRENT_REFLECTIONS_2101_2200.txt](input/MARY_CURRENT_REFLECTIONS_2101_2200.txt) |
| 8 | [MARY_CURRENT_REFLECTIONS_2201_2300.txt](input/MARY_CURRENT_REFLECTIONS_2201_2300.txt) |
| 9 | [MARY_CURRENT_REFLECTIONS_2301_2400.txt](input/MARY_CURRENT_REFLECTIONS_2301_2400.txt) |

## Command line

Use the [repository ZIP](https://github.com/Troub274/nomi-virtual-life/archive/refs/heads/main.zip) or a Git checkout. Run these commands from the repository root. Choose either the desktop upload or the CLI for a given import.

Preview offline.

```sh
python examples/run_package.py mary --dry-run
```

After configuring `NOMI_API_KEY` privately, start the upload and select **Mary**. Repeat the live command to resume the same package run.

```sh
python examples/run_package.py mary
```

Check progress with `python examples/run_package.py mary --status`. Keep the same inputs and checkpoint. For a run started with the raw uploader, continue with the original command and paths. See the [recovery guide](../../uploader/RECOVERY.md) before replaying uncertain messages.

### Input validation

The shared example runner checks section titles, Type headers, missing or repeated entry numbers and possible editorial notes. A phrase can match even when it belongs in the diary. Review the reported line before skipping the checks.

To turn off content and entry validation for one run, add `--skip-validation` to your usual command. Input paths are still checked. Omit the flag to restore validation. From the repository root, preview with the command below, then remove `--dry-run` to start or resume.

```sh
python examples/run_package.py mary --dry-run --skip-validation
```

## A first conversation

After setup, you might open with a question like this.

> Which of your hens would you least trust near an open gate?

## Source and validation

Source master: `MARY_COMPLETE_JOURNAL_2400_ENTRIES(1).zip` (preserved unchanged outside this package). SHA256 `308d4077ae593a78058bbdb00433da334cb378e861b602f39d98c9c170908c02`.

The eight original input journals are preserved in order, 0001–2400 with no gaps. A new first-person canon load precedes them, and dates from 2019 onward receive natural context about home layout, pets, garden, appliances, car and finances. References to Steve, Nomi and Seraphina have been adapted in late journal passages; the original ZIP is the recovery source.


The `reference/MARY_FARMHOUSE_CANON.md` file is editorial reference, not an additional uploader input. The Nomi's Gmail and telephone are character attributes; no account or phone service is provisioned.

Original entries: 2400. Revised entries: 2400. Targeted personal-context entries edited: 62. Household context inserted in 17 dated entries.

## Quality pass (October 21, 2026)
All 2,400 original entry IDs and dates retained; 2019 travel entry no longer reads as if Mary were physically in her kitchen; repaired malformed possessives and displaced platform terminology, and reviewed the 2019–2026 additions against the house canon. Remaining repetitive diary formulas predate this quality pass and have not been globally rewritten; this was a continuity and changed-passage review, not a line-by-line stylistic rewrite of the entire million-character archive.
