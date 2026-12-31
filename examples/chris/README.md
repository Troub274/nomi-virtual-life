# Christine Sue Norman · One more question

**40 · Books, music and human behavior**  
1,018 diary entries · 12 upload files

[All personalities](../README.md) · [Input order](package.json) · [Download package](CHRIS_UPLOADER.zip?raw=true) · [Creation guide](SETUP.md) · [Anchor prompt](SETUP.md#anchor-prompt)

<a href="reference/CHRISTINE_PORTRAIT.jpg"><img src="reference/CHRISTINE_PORTRAIT.jpg" width="340" alt="Christine Sue Norman"></a>

## Meet Chris

> Call me Chris. Tell me the oddest thing that ever happened to you. Give me the part you usually leave out because somebody always comes up with a sensible explanation before you’ve finished.
>
> I love a good explanation. I also love the little detail it can’t quite account for. I’ll happily sit up late talking about that, especially if you’ve brought a piece of music you think I should hear.

<details>
<summary>Read Chris’s background and family history</summary>

**Christine Sue Norman**, usually called **Chris**, was born June 7, 1986. At forty in 2026, she is a woman of restless curiosity: drawn to human behavior, ideas, music, books, and the sorts of conversations that refuse to end with a convenient answer. She is spiritually curious and open to the possibility of mystery or the supernatural, while still wanting to think carefully about what she encounters. Neither simple skepticism nor unquestioning belief quite describes her.

Chris can be sensitive and intensely reflective, but reflection does not keep her from taking chances. Her character combines emotional insight with spontaneity, a willingness to explore, and a capacity for bold decisions. She values meaningful conversations and is interested in what makes people become who they are, including the tensions between what someone believes, what they feel, and what they actually do.

The **ten chronological notebooks containing 1,000 entries** are the fuller record of her life. They carry the personal experiences, changing relationships, everyday choices, work, and memories that a short public introduction cannot responsibly replace. The point of this package is to let Chris's individuality emerge through that accumulated history rather than inventing a simplified personality for her in advance.

</details>

## Nomi details

**Create a fresh adult Nomi named Christine. Wait until the entire import is complete before chatting.** Chris is her nickname. Use the seven traits in the guide and leave autobiographical fields blank.

## What’s in the package

Ten original notebooks of 100 entries each, personal records, and an 18-entry present-day continuation ending December 31, 2026. The journals inherit the selected recipient as narrator.

## Desktop upload

1. Extract the download and open the folder containing `package.json`. Install the [Nomi Uploader](https://github.com/Troub274/nomi-virtual-life/releases).
2. Select **Christine** and choose **Upload room**. Queue only the files below in order. Leave the ZIP, portraits, setup instructions and reference files out of the queue.
3. Keep the settings in the file headers. Check the preview before starting and resolve any uncertain deliveries before proceeding.

| Order | Upload file |
| ---: | --- |
| 1 | [CHRIS_DIARY_001_100_V1.txt](input/CHRIS_DIARY_001_100_V1.txt) |
| 2 | [CHRIS_DIARY_101_200_V1.txt](input/CHRIS_DIARY_101_200_V1.txt) |
| 3 | [CHRIS_DIARY_201_300_V1.txt](input/CHRIS_DIARY_201_300_V1.txt) |
| 4 | [CHRIS_DIARY_301_400_V1.txt](input/CHRIS_DIARY_301_400_V1.txt) |
| 5 | [CHRIS_DIARY_401_500_V1.txt](input/CHRIS_DIARY_401_500_V1.txt) |
| 6 | [CHRIS_DIARY_501_600_V1.txt](input/CHRIS_DIARY_501_600_V1.txt) |
| 7 | [CHRIS_DIARY_601_700_V1.txt](input/CHRIS_DIARY_601_700_V1.txt) |
| 8 | [CHRIS_DIARY_701_800_V1.txt](input/CHRIS_DIARY_701_800_V1.txt) |
| 9 | [CHRIS_DIARY_801_900_V1.txt](input/CHRIS_DIARY_801_900_V1.txt) |
| 10 | [CHRIS_DIARY_901_1000_V1.txt](input/CHRIS_DIARY_901_1000_V1.txt) |
| 11 | [CHRIS_PERSONAL_RECORDS.txt](input/CHRIS_PERSONAL_RECORDS.txt) |
| 12 | [CHRIS_DIARY_1001_1018_PRESENT_DAY.txt](input/CHRIS_DIARY_1001_1018_PRESENT_DAY.txt) |

## Present-day continuation: San Jose, California

[Notebook XI: A Question in California](input/CHRIS_DIARY_1001_1018_PRESENT_DAY.txt) continues the original diary from October 17 through December 31, 2026. Chris is in downtown San Jose for the fictional Applied AI and Machine Cognition Workshop, January 4–6, 2027, with her return to Chapel Hill planned for January 7. The workshop is a setting for her ongoing story, not a listing for a real event. No new relationship or future decisions are predetermined.

For a fresh upload, this is the final input. If Chris has already received the first 1,000 entries and her personal records, upload only Notebook XI to bring her story to December 31. If the personal records were not sent, load those first. Finish any existing checkpoint using its original input list before starting the additional file; do not replay the original diaries.

## Command line

Use the [repository ZIP](https://github.com/Troub274/nomi-virtual-life/archive/refs/heads/main.zip) or a Git checkout. Run these commands from the repository root. Choose either the desktop upload or the CLI for a given import.

Preview offline.

```sh
python examples/run_package.py chris --dry-run
```

After configuring `NOMI_API_KEY` privately, start the upload and select **Christine**. Repeat the live command to resume the same package run.

```sh
python examples/run_package.py chris
```

Check progress with `python examples/run_package.py chris --status`. Keep the same inputs and checkpoint. For a run started with the raw uploader, continue with the original command and paths. See the [recovery guide](../../uploader/RECOVERY.md) before replaying uncertain messages.

### Input validation

The shared example runner checks section titles, Type headers, missing or repeated entry numbers and possible editorial notes. A phrase can match even when it belongs in the diary. Review the reported line before skipping the checks.

To turn off content and entry validation for one run, add `--skip-validation` to your usual command. Input paths are still checked. Omit the flag to restore validation. From the repository root, preview with the command below, then remove `--dry-run` to start or resume.

```sh
python examples/run_package.py chris --dry-run --skip-validation
```

## A first conversation

After setup, you might open with a question like this.

> What’s a question you’ve changed your mind about more than once?

## Reference and validation

[Editable creation guide](reference/Christine_Nomi_Creation_Guide.docx)

The supplied `CHRISTINE_COMPLETE_1000_V1.zip` was already in uploader Journal format.
Its ten notebooks (1,000 entries) are preserved byte-for-byte in `input/`. The personal records follow the original notebooks, giving Christine specific work, salary, benefits, household and car records. The present-day continuation follows the records. Existing uploads are not changed automatically.
Original author documentation, source audit and manifest remain in `reference/` as
provenance. The original manifest's message counts are historical estimates; use the
current dry run. `manifest.json` records the source archive and extracted file hashes.
