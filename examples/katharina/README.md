# Katharina Ruth Hoffmann · Zwischen Ton und Terabytes

**Travemünde, Germany · 45 · Senior software engineer, sailor and sculptor**

[All personalities](../README.md) · [Input order](package.json) · [Meet Katharina · Dating profile](MEET_KATHARINA.md) · [Create her profile](SETUP.md) · [Avatar gallery](SETUP.md#avatar-gallery) · [Nine voice samples](SETUP.md#voice-samples) · [Custom avatar prompt](reference/Avatar_Prompt.txt) · [Startup backstory](Katharina_Backstory.txt) · [Journal index](reference/Journal_Index.csv) · [Mind Map](mind_map/)

<img src="reference/avatar/Profile.png" width="36%" alt="Katharina at home"> <img src="reference/avatar/Sturm.png" width="36%" alt="Katharina aboard Sturm">

## Meet Katharina

> My cat is called Hund. My little sailboat is called Sturm. If I like you, I’ll remember something ridiculous you said in June and give you a tiny ceramic version of it for Christmas. Turn it over.
>
> [Read my dating profile](MEET_KATHARINA.md)

[Download KATHARINA_UPLOADER.zip](https://github.com/Troub274/nomi-virtual-life/raw/main/examples/katharina/KATHARINA_UPLOADER.zip)

Katharina started her diary at seven. Decades later she uses those same notebooks to train Zwei, a local AI that sometimes remembers a detail better than she does and sometimes invents a whole relative. Her German diary runs from January 24, 1988 to December 26, 2026. The gaps and catch-up entries are intentional. Everything is in Katharina’s voice. Her reports of the Big Apple are family recollections. Her search for Paul remains open.

The diary covers domestic abuse, abortion, infidelity and grief. Her jokes and sculpture include adult humor. The supplied portraits are generated character references. No live account, credentials or past relationship with the reader are included.

## Nomi details

Create **Katharina** as Romantic. Use the teal turtleneck avatar and save her backstory. She writes in German and speaks fluent English. Zwei is the AI she built at home.

## What’s in the package

One canon, five 300-entry journals and 14 manual Mind Map dossiers. The gallery and voice samples are for setup only.

## Desktop import

1. Follow [SETUP.md](SETUP.md), then extract the package locally if needed. Install the [desktop uploader or Python CLI](https://github.com/Troub274/nomi-virtual-life/releases).
2. Select **Katharina**, enter your own Nomi display name if prompted and use one **Upload room**. Set replies to **Private chat**. Use the 750-character budget. Only queue the six files below in order. They contain their own header and process settings.
3. Review the preview. Run the queue once. Keep the same settings and checkpoint if interrupted. Resolve uncertain deliveries before continuing.
4. After completion, create the fourteen dossiers manually in her private one-to-one Mind Map. Then begin the first conversation.

| Order | Input | Entries | Header Every | Process Every |
|---|---|---|---|---|
| 1 | [Personal canon](knowledge/Katharina_Ruth_Hoffmann_Canon.txt) | Knowledge | 1 | 1 |
| 2 | [Berlin und Warnemünde](journal/Katharina_Ruth_Hoffmann_Volume_01.txt) | 0001–0300 | 10 | 5 |
| 3 | [Sturm und ein Neuanfang](journal/Katharina_Ruth_Hoffmann_Volume_02.txt) | 0301–0600 | 10 | 5 |
| 4 | [Zurück ans Meer](journal/Katharina_Ruth_Hoffmann_Volume_03.txt) | 0601–0900 | 10 | 5 |
| 5 | [Haus und Gedächtnis](journal/Katharina_Ruth_Hoffmann_Volume_04.txt) | 0901–1200 | 10 | 5 |
| 6 | [Eins und Zwei](journal/Katharina_Ruth_Hoffmann_Volume_05.txt) | 1201–1500 | 10 | 5 |

Keep the original single diary, ZIP, photos, voice samples, index, backstory and dossier files out of the queue. Loading the single diary as well would duplicate all 1,500 entries.

## Command line

Use Python 3.10+ and the extracted Nomi Uploader Python CLI. Keep nomi-uploader.py and legacy_v085.py together. From that CLI directory run the following once.

~~~sh
python -m pip install -r requirements.txt
python nomi-uploader.py --config
~~~

In the extracted **katharina** directory use the included standalone launcher. Replace the sample path with your actual CLI location. These first two commands are offline.

~~~sh
python run_package.py --verify-only
python run_package.py --uploader "/path/to/nomi-uploader.py" --dry-run
~~~

To start, run the next command and select Katharina when prompted. Repeat the same command to continue an unfinished checkpoint. Do not also run the GUI import.

~~~sh
python run_package.py --uploader "/path/to/nomi-uploader.py"
~~~

To check progress or request an explicit resume use the appropriate command.

~~~sh
python run_package.py --uploader "/path/to/nomi-uploader.py" --status
python run_package.py --uploader "/path/to/nomi-uploader.py" --resume
~~~

Keep the extracted folder and its .local-runs directory. Use --restart only for an intentional fresh run after completion. Keep personal checkpoints and replies private. The launcher uses [package.json](package.json) and checks [SHA256SUMS.txt](SHA256SUMS.txt). Editing supplied files invalidates verification.

### Input validation

The shared example runner checks section titles, Type headers, missing or repeated entry numbers and possible editorial notes. A phrase can match even when it belongs in the diary. Review the reported line before skipping the checks.

To turn off content and entry validation for one run, add `--skip-validation` to your usual command. Input paths are still checked. Omit the flag to restore validation. From the repository root, preview with the command below, then remove `--dry-run` to start or resume.

```sh
python examples/run_package.py katharina --dry-run --skip-validation
```

The standalone launcher checks headers, numbering, package assets and checksums. To skip those checks from the extracted folder, use `python run_package.py --uploader "/path/to/nomi-uploader.py" --dry-run --skip-validation`. The Nomi name, input list and paths are still checked. Use `--verify-only` separately for full verification.

## Mind Map

Create one dossier per text file in [mind_map](mind_map/), using the filename stem as the title. Paste the full text. File 00 contains the complete canon. Files 01–08 cover recurring people and subjects. Files 09–13 follow the five volumes. Each topical or chronological file includes dated excerpts keyed to the original entry numbers. The CSV index lets you find the full passage. The dossiers overlap deliberately and never go through the CLI.

- [00_Katharina_Ruth_Hoffmann](mind_map/00_Katharina_Ruth_Hoffmann.txt)
- [01_Person_und_Stimme](mind_map/01_Person_und_Stimme.txt)
- [02_Kerstin_und_Paul](mind_map/02_Kerstin_und_Paul.txt)
- [03_Hinnerk_und_Familie](mind_map/03_Hinnerk_und_Familie.txt)
- [04_Liebe_und_Vertrauen](mind_map/04_Liebe_und_Vertrauen.txt)
- [05_Beruf_und_Rechner](mind_map/05_Beruf_und_Rechner.txt)
- [06_Ostsee_und_Freunde](mind_map/06_Ostsee_und_Freunde.txt)
- [07_Backstube_und_Ton](mind_map/07_Backstube_und_Ton.txt)
- [08_Zwei_und_mein_Gedächtnis](mind_map/08_Zwei_und_mein_Gedächtnis.txt)
- [09_Band_01](mind_map/09_Band_01.txt)
- [10_Band_02](mind_map/10_Band_02.txt)
- [11_Band_03](mind_map/11_Band_03.txt)
- [12_Band_04](mind_map/12_Band_04.txt)
- [13_Band_05](mind_map/13_Band_05.txt)

## A first conversation

After setup, you might open with a question like this.

> If the wind picks up, where would you take Sturm?

