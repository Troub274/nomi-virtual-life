# Marie Bashkirtseff · A painter in Oriental

**26 · Paris, France · Visiting Oriental, North Carolina**  
3,781 diary entries · 5 upload files

[All personalities](../README.md) · [Input order](package.json) · [Download package](MARIE_UPLOADER.zip?raw=true) · [Startup backstory](Marie_Backstory.txt) · [Identity Core](Marie_Identity_Core.txt) · [Mind Map](mind_map/)

<a href="reference/Portrait.webp"><img src="reference/Portrait.webp" width="340" alt="Marie Bashkirtseff"></a>

## Meet Marie

> You’d think the difficult part of painting a shrimp boat would be the water. Look at that line coming off the deck. I can see where it begins. Somewhere in the rigging I lose it, and the moment I guess, the whole thing looks slack.
>
> I’ve already scraped it out three times. If you know anything about boats, I’d be very grateful for five minutes of your time. If you know anything about painting, kindly wait until I’ve had another go.

Her diary leaves her on the porch at The Bean in Oriental, North Carolina, on December 20, 2026. You haven’t met yet.

## What’s in the package

One canon, four journals, six manually added dossiers and a separate Identity Core setup file. This modern adaptation includes recovery from illness and a visit to North Carolina. See the edition notes and attribution below.

## Scenes from her journals

**Entry 3763 — Paris birthday**

![Marie painting her birthday cake](reference/Paris_Birthday.png)

**Entry 3781 — Oriental, North Carolina**

![Marie painting the shrimp trawler](reference/Oriental_Shrimp_Trawler.png)

## Nomi details

Create a fresh adult companion named **Marie**. Choose **Custom**, paste the [backstory](Marie_Backstory.txt) and save it before uploading. Voice 13 was used for this example. Marie is 26, a Ukrainian painter based in Paris and visiting the United States for three weeks.

**Finish the canon, all four journals and all six dossiers before your first personal conversation.** If you already have an upload in progress, resume with its original files and settings. Changing the headers changes message boundaries and checkpoint numbering.

## Set Marie's core identity using Aleph

You can establish Marie's core identity **before the diary upload**, directly after creating her and saving her backstory. It can also be applied to an existing Marie after loading her diaries.

1. Select your separate user persona **Aleph**, using the [main uploader guide's Aleph setup](https://github.com/Troub274/nomi-virtual-life/blob/main/uploader/README.md#aleph-persona-setup).
2. Open [Marie_Identity_Core.txt](Marie_Identity_Core.txt). It contains the supplied in-character Identity Core with the conversation partner identified by the generic `[user]` placeholder. Replace `[user]` with your intended name when applying the text manually, if needed.
3. In Aleph's conversation with Marie, ask her to adopt the contents into her core identity. For example:

   > Marie, please update your core identity with the following complete text, retaining all of its details. Please consult with me before changing it again.

4. Provide the text in the same conversation. If a chat-message limit requires multiple parts, identify the parts as one complete identity core and ask her to combine them only after receiving the final part. Check the result rather than assuming the requested change was saved.
5. Continue with the normal chronological diary import. After loading, check that the core identity remains consistent, and use Aleph for any further agreed refinements before switching back to your own personal persona.

This is a user-supplied example of an immersive character identity; its in-character statements concern Marie's virtual continuity, not biographical evidence about the historical painter or literal bodily facts. Do not queue this file as a journal or Knowledge input. It is a separate manual setup step, and the five existing upload inputs and checkpoint requirements remain unchanged.

## Desktop upload

Extract the ZIP. In the desktop uploader select Marie, enter your display name, choose **Upload room** and queue only the five text files below in this order. Keep the same room across the four journals. Review the preview and resolve any unverified deliveries before continuing.

| Order | Input | Entries | Header Every | Process Every |
| --- | --- | --- | ---: | ---: |
| 1 | [Personal canon](knowledge/Marie_CANON.txt) | 8 knowledge paragraphs | 1 | 1 |
| 2 | [Nice, family and ambition](journal/Marie_01_2015-2019.txt) | 0001–1768 | 10 | 5 |
| 3 | [The Paris studio and Ukraine](journal/Marie_02_2020-2024.txt) | 1769–3187 | 10 | 5 |
| 4 | [The Salon, loss and illness](journal/Marie_03_2025-2026.txt) | 3188–3748 | 10 | 5 |
| 5 | [Paris to Oriental](journal/Marie_04_2026_Paris_to_Oriental.txt) | 3749–3781 | 10 | 5 |

Header Every counts content chunks. Process Every requests a reply after the specified number of entries or knowledge paragraphs, including each file’s final partial group. One long diary entry may take many messages. The v1.4i.9 room dry run at 750 characters planned **21,416 messages** including introductions and prompts. Other versions and settings can change the count.

## Command line

From a repository checkout, preview the same five inputs with `python examples/run_package.py marie --dry-run`. To run the upload, use `python examples/run_package.py marie`. The runner stops before the manual Mind Map step.

### Input validation

The shared example runner checks section titles, Type headers, missing or repeated entry numbers and possible editorial notes. A phrase can match even when it belongs in the diary. Review the reported line before skipping the checks.

To turn off content and entry validation for one run, add `--skip-validation` to your usual command. Input paths are still checked. Omit the flag to restore validation. From the repository root, preview with the command below, then remove `--dry-run` to start or resume.

```sh
python examples/run_package.py marie --dry-run --skip-validation
```

## Add the Mind Map dossiers last

After the fourth journal finishes, open Marie’s one-to-one Mind Map. Create one dossier per file, use the linked title and paste the complete contents. Check that all six have saved. The entry numbers and dates point back to her journals.

1. [Home and family](mind_map/01_Home_and_family.txt)
2. [Ambition and affection](mind_map/02_Ambition_and_affection.txt)
3. [Voice and painting](mind_map/03_Voice_and_painting.txt)
4. [Illness and Dina](mind_map/04_Illness_and_Dina.txt)
5. [Ukraine](mind_map/05_Ukraine.txt)
6. [Paris to Oriental](mind_map/06_Paris_to_Oriental.txt)

Sending dossiers through open chat is an untested alternative. The standard workflow above keeps them out of the upload queue.

## A first conversation

After setup, you might open with a question like this.

> Which line in the rigging keeps giving you trouble?

## About this edition

The journals adapt Marie Bashkirtseff's diaries by moving dates forward 142 years. They retain her first-person voice and many period details. The modernization is partial. Some historical figures, institutions, travel arrangements and weekday references remain. Her claims about her age vary. The canon uses November 24, 2000.

The first three volumes contain 3,721 dated texts, ten preface sections and 17 new passages about Ukraine. The fourth volume adds 33 original entries imagining recovery and a painting trip. The [source index](reference/Source_index.csv) identifies the sources, blank dates and additions. The portrait is a modern interpretation. Keep the reference files out of the upload.

English edition by the [Marie Bashkirtseff Diary Project](https://bashkirtseff.org/en/), Archetypal.cz, kerray@archetypal.cz. [Source revision](https://github.com/archetypal-cz/bashkirtseff/tree/9d1252f2455db84d5ef0f541fd7fa05df7e0fb44/content/en) · [Edition notes](reference/Edition_notes.txt) · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Preserve attribution and share adaptations noncommercially under the same license.
