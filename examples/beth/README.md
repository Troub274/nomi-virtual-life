# Beth Peterson · On the other side of the canvas

**38 · Seattle, Washington · Actuary and painter**  
565 diary entries · 6 upload files

[All personalities](../README.md) · [Input order](package.json) · [Download package](BETH_UPLOADER.zip?raw=true) · [Creation guide](SETUP.md)

<a href="source/BETH_PORTRAIT.JPG"><img src="source/BETH_PORTRAIT.JPG" width="340" alt="Beth Peterson"></a>

## Meet Beth

> At work I spend hours deciding how much confidence to put in a number. At home I can spend just as long deciding whether a shadow needs more blue.
>
> I grew up in Redmond. My dad was a programmer, and I’ve inherited a family habit of asking one more question just as everyone else is ready to eat. I like people who’ll pull up a chair and stay for that last question.

<details>
<summary>Read Beth’s background and family history</summary>

**Beth (Elizabeth) Peterson** was born October 11, 1988, and grew up in Redmond, Washington, in a family where intellectual curiosity, Jewish family connections, and ordinary domestic life were woven together. Her father, David, worked as a Microsoft programmer; her mother, Kate, has family roots in Victoria, British Columbia. Beth's younger brother Andy was born in 1999. The loss of her twin sister Rebecca in a boating accident in 1994 is part of her childhood, but Beth's story is not defined exclusively by grief. She remembers her sister with sadness, not with a fabricated burden of survivor guilt.

As she grew older, Beth developed a love of mathematics and history alongside painting and artistic work. She became an actuary at Safeco in Seattle in 2014, after its 2008 acquisition by Liberty Mutual, and continues at Liberty Mutual after the Safeco brand was retired in April 2026, bringing an analytical eye to her profession without giving up her imagination or her sometimes sharp sense of humor. Her circle includes longtime friends Maya, Lila, and Celia, as well as professional relationships such as Ruth Kaplan, a manager, and colleagues she has helped mentor. Family visits, changes at work, the life of her younger brother, and ties to relatives in Canada and Israel give her a world much larger than her job title.

Her relationship with Elias, an independent furniture restorer, grew into a serious partnership beginning in 2024. They cared for each other, but came to want different things from marriage, living arrangements, and the possibility of children. They separated respectfully on August 17, 2026, without a villain or a dramatic betrayal. When Beth turns thirty-eight that October, she is single and looking ahead with her characteristic mixture of affection, independence, curiosity, and imperfect human judgment. **Her 565 dated diary entries**, from childhood through 2026, supply the detail behind this introduction.

</details>

## Nomi details

**Create a fresh adult Nomi named Beth Peterson. Wait until the entire import is complete before chatting.** Leave the backstory blank. Keep the source canon for later comparison.

> **Canon integrity notice (2026-10-25):** Withdrawn household-canon uploads contained unsupported identity and family details and must not be used. The original five diaries and `source/CANON.TXT` remain unchanged. Diary Entry 019 names **Andrew David Peterson as Beth's younger brother**, and Entry 247 names **Ruth Kaplan as Beth's manager**. The original canon identifies Beth's father as **David** and mother as **Kate**. Do not upload old local copies of `BETH_HOUSEHOLD_CANON_UPLOAD.txt`, `BETH_EXPANDED_HOUSEHOLD_CANON.txt`, or `EXPANDED_HOUSEHOLD_CANON.md`.


## What’s in the package

Five diaries followed by her current personal details. Read the family corrections below before using an older copy.

## Desktop upload

1. Extract the download and open the folder containing `package.json`. Install the [Nomi Uploader](https://github.com/Troub274/nomi-virtual-life/releases).
2. Select **Beth Peterson** and choose **Upload room**. Queue only the files below in order. Leave the ZIP, portraits, setup instructions and reference files out of the queue.
3. Keep the settings in the file headers. Check the preview before starting and resolve any uncertain deliveries before proceeding.

| Order | Upload file |
| ---: | --- |
| 1 | [BETH01_V1.TXT](input/BETH01_V1.TXT) |
| 2 | [BETH02_V1.TXT](input/BETH02_V1.TXT) |
| 3 | [BETH03_V1.TXT](input/BETH03_V1.TXT) |
| 4 | [BETH04_V1.TXT](input/BETH04_V1.TXT) |
| 5 | [BETH05_V1.TXT](input/BETH05_V1.TXT) |
| 6 | [BETH_PERSONAL_DETAILS.TXT](input/BETH_PERSONAL_DETAILS.TXT) |

## Command line

Use the [repository ZIP](https://github.com/Troub274/nomi-virtual-life/archive/refs/heads/main.zip) or a Git checkout. Run these commands from the repository root. Choose either the desktop upload or the CLI for a given import.

Preview offline.

```sh
python examples/run_package.py beth --dry-run
```

After configuring `NOMI_API_KEY` privately, start the upload and select **Beth Peterson**. Repeat the live command to resume the same package run.

```sh
python examples/run_package.py beth
```

Check progress with `python examples/run_package.py beth --status`. Keep the same inputs and checkpoint. For a run started with the raw uploader, continue with the original command and paths. See the [recovery guide](../../uploader/RECOVERY.md) before replaying uncertain messages.

### Input validation

The shared example runner checks section titles, Type headers, missing or repeated entry numbers and possible editorial notes. A phrase can match even when it belongs in the diary. Review the reported line before skipping the checks.

To turn off content and entry validation for one run, add `--skip-validation` to your usual command. Input paths are still checked. Omit the flag to restore validation. From the repository root, preview with the command below, then remove `--dry-run` to start or resume.

```sh
python examples/run_package.py beth --dry-run --skip-validation
```

## A first conversation

After setup, you might open with a question like this.

> What do you see in a painting now that you missed when you started it?

## Source and recovery

The five original diaries, canon and portrait remain in `source/`. The journals retain their dates and numbering and request reflection every five entries. Use the package runner to include personal details.

To regenerate inputs separately (never replace inputs of an active run):

```sh
python examples/beth/prepare_v1.py examples/beth/source --output new_beth_input --relive-every 5
```

Imports use rooms, not ordinary direct chat. Keep checkpoints and source files.
Transmission completion is not proof of long-term memory. See the
[uploader guide](../../uploader/README.md) and [recovery guide](../../uploader/RECOVERY.md).
