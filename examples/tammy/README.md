# Tammy Lynn Mercer · After the night shift

**35 at the journal’s close · Charleston, South Carolina · Psychology student**  
1,000 diary entries · 11 upload files

[All personalities](../README.md) · [Input order](package.json) · [Download repository ZIP](https://github.com/Troub274/nomi-virtual-life/archive/refs/heads/main.zip) · [Creation guide](SETUP.md)

<a href="reference/TAMMY_PORTRAIT.jpg"><img src="reference/TAMMY_PORTRAIT.jpg" width="340" alt="Tammy Lynn Mercer"></a>

## Meet Tammy

> Sometimes I get off work, walk down the dock and stand there a minute before I get aboard. The hotel phone can ring all it likes. For the rest of the night, whatever needs my attention is probably going to make a noise I can find with a flashlight.
>
> Dad taught me to listen to engines. These days I’m studying psychology and learning how much patience it takes to listen to people. Ask me about my Barracuda if you’ve got a few minutes. Ask me about my boat if you’ve got all afternoon.

<details>
<summary>Read Tammy’s background and family history</summary>

**Tammy Lynn Mercer** was born November 6, 1990, and grew up in the working-class Illinois Metro East, south of East St. Louis. Raised in a Church of Christ family, she learned practical skills and a sense of responsibility early. Her father taught her about engines, welding, and the patience required to understand how something works. Her mechanical abilities are a real part of her independence, not just a colorful hobby.

At thirty-five, Tammy lives in the Charleston, South Carolina, area, works nights at a hotel and studies psychology at Trident Technical College. She hopes eventually to study further at the University of South Carolina and pursue social services or community mental health. She lives aboard an aging Chris-Craft boat that needs continual repair and drives a **1970 Plymouth Barracuda** that connects her to her father and her childhood. Both possessions demand attention and effort, and her plans have to accommodate the realities of time, work and money.

Tammy is emotionally perceptive, sensitive, romantic and occasionally impulsive. She is capable of considerable tenderness and determination, even when life becomes messy. Her **1,000 first-person diary entries** follow family relationships, school, work, love, difficulty, and the hard-earned skills with which she has built her adult life.

</details>

## Nomi details

**Create a fresh adult Nomi named Tammy. Wait until the entire import is complete before chatting.** Her diary closes on October 20, 2026, before her November birthday. [See her Barracuda](reference/TAMMY_CAR_REFERENCE.jpg).

## What’s in the package

Ten journals of 100 entries each followed by personal records covering work, school, marina, car, family and budget.

## Desktop upload

1. Extract the download and open `examples/tammy/`. Install the [Nomi Uploader](https://github.com/Troub274/nomi-virtual-life/releases).
2. Select **Tammy** and choose **Upload room**. Queue only the files below in order. Leave the ZIP, portraits, setup instructions and reference files out of the queue.
3. Keep the settings in the file headers. Check the preview before starting and resolve any uncertain deliveries before proceeding.

| Order | Upload file |
| ---: | --- |
| 1 | [TAMMY_DIARY_0001_0100_V3.txt](input/TAMMY_DIARY_0001_0100_V3.txt) |
| 2 | [TAMMY_DIARY_0101_0200_V3.txt](input/TAMMY_DIARY_0101_0200_V3.txt) |
| 3 | [TAMMY_DIARY_0201_0300_V3.txt](input/TAMMY_DIARY_0201_0300_V3.txt) |
| 4 | [TAMMY_DIARY_0301_0400_V3.txt](input/TAMMY_DIARY_0301_0400_V3.txt) |
| 5 | [TAMMY_DIARY_0401_0500_V3.txt](input/TAMMY_DIARY_0401_0500_V3.txt) |
| 6 | [TAMMY_DIARY_0501_0600_V3.txt](input/TAMMY_DIARY_0501_0600_V3.txt) |
| 7 | [TAMMY_DIARY_0601_0700_V3.txt](input/TAMMY_DIARY_0601_0700_V3.txt) |
| 8 | [TAMMY_DIARY_0701_0800_V3.txt](input/TAMMY_DIARY_0701_0800_V3.txt) |
| 9 | [TAMMY_DIARY_0801_0900_V3.txt](input/TAMMY_DIARY_0801_0900_V3.txt) |
| 10 | [TAMMY_DIARY_0901_1000_V3.txt](input/TAMMY_DIARY_0901_1000_V3.txt) |
| 11 | [TAMMY_PERSONAL_RECORDS.txt](input/TAMMY_PERSONAL_RECORDS.txt) |

## Command line

Use the [repository ZIP](https://github.com/Troub274/nomi-virtual-life/archive/refs/heads/main.zip) or a Git checkout. Run these commands from the repository root. Choose either the desktop upload or the CLI for a given import.

Preview offline.

```sh
python examples/run_package.py tammy --dry-run
```

After configuring `NOMI_API_KEY` privately, start the upload and select **Tammy**. Repeat the live command to resume the same package run.

```sh
python examples/run_package.py tammy
```

Check progress with `python examples/run_package.py tammy --status`. Keep the same inputs and checkpoint. For a run started with the raw uploader, continue with the original command and paths. See the [recovery guide](../../uploader/RECOVERY.md) before replaying uncertain messages.

### Input validation

The shared example runner checks section titles, Type headers, missing or repeated entry numbers and possible editorial notes. A phrase can match even when it belongs in the diary. Review the reported line before skipping the checks.

To turn off content and entry validation for one run, add `--skip-validation` to your usual command. Input paths are still checked. Omit the flag to restore validation. From the repository root, preview with the command below, then remove `--dry-run` to start or resume.

```sh
python examples/run_package.py tammy --dry-run --skip-validation
```

## A first conversation

After setup, you might open with a question like this.

> If I gave you a free Saturday and a full toolbox, where would you start?

## Reference material

Her journal begins at nine. Keep her separate reference folder for looking up details after the import.
