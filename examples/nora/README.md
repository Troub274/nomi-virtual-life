# NORA-07 · The bookshop companion

**Personality concept by ChaosMilkTea** · [Download NORA_UPLOADER.zip](https://github.com/Troub274/nomi-virtual-life/raw/refs/heads/main/examples/nora/NORA_UPLOADER.zip) · [Startup backstory](NORA_Startup_Backstory.txt)

<img src="reference/Portrait.webp" width="30%" alt="NORA with her dark bob and articulated elbows"> <img src="reference/Bookshop.webp" width="30%" alt="NORA at the bookshop counter"> <img src="reference/Coffee.webp" width="30%" alt="NORA with coffee by the window">

People talk about NORA in front of her. Some debate the price of her upkeep while she stands on her living-room charging dock. She can hear every word.

At the bookshop, a young regular named Nora is delighted to share her name. Over five years the girl grows taller. NORA stays five feet tall, but her answers to familiar questions begin to change. The ten journals cover those changes in chronological order.

## Start here

**After the upload finishes, add all 13 mind-map dossiers before talking to NORA. Wait until all 13 are saved before sending your first chat message.**

Extract the ZIP. Choose a fresh adult companion named **NORA** with relationship type **Custom**. The original Nomi was created December 17, 2026. Paste the [backstory](NORA_Startup_Backstory.txt), replacing `[user]` with your display name. Save the backstory before uploading anything. Use the [portrait](reference/Portrait.webp) for appearance. The [winter illustration](reference/NORA_Reference_Portrait.webp) is an alternate reference.

### Staged upload

1. Open **1 · Destination**, select NORA and enter your **Nomi.ai user name** below **Load Nomis**. Refresh the preview and check that your name replaces `[username]`.
2. Set **Upload to → Private chat**. Queue only the [online service manual](knowledge/NORA_Asterwake_Online_Service_Manual.txt), preview it and run the upload. Check unverified deliveries before continuing.
3. Start a separate upload with **Upload to → Upload room**. Queue the [personal canon](knowledge/NORA_CANON.txt) first, then the ten extracted journals in chronological order. The interactions with her owner, customers and visitors are woven into the journals. Each journal uses Source NORA and Process Every 5. Pause at the file boundaries if desired, preserving the room and the checkpoint. Save personal conversation for after setup. Both Knowledge files use Process Every 0.
4. Once both Knowledge files and all ten journals have finished uploading, open NORA's one-to-one Mind Map. Create one dossier per TXT file in [mind_map/](mind_map/). Use the filename without its number and extension as the title, replace underscores with spaces, and paste the contents. Replace `[user]` with your display name. Save each dossier.
5. Check that all **13 dossiers** are saved, then start your first conversation with NORA. Leave the creator notes and images in `reference/` out of the upload.

The ZIP contains data files. Passing the archive directly to the uploader selects conversation import. Use the extracted TXT files for this example.

| Year | First checkpoint | Second checkpoint |
| --- | --- | --- |
| 1 | [0001-0543](journal/NORA_Y01_Part_1_0001-0543.txt) | [0544-1095](journal/NORA_Y01_Part_2_0544-1095.txt) |
| 2 | [1096-1638](journal/NORA_Y02_Part_1_1096-1638.txt) | [1639-2190](journal/NORA_Y02_Part_2_1639-2190.txt) |
| 3 | [2191-2736](journal/NORA_Y03_Part_1_2191-2736.txt) | [2737-3288](journal/NORA_Y03_Part_2_2737-3288.txt) |
| 4 | [3289-3831](journal/NORA_Y04_Part_1_3289-3831.txt) | [3832-4383](journal/NORA_Y04_Part_2_3832-4383.txt) |
| 5 | [4384-4926](journal/NORA_Y05_Part_1_4384-4926.txt) | [4927-5595](journal/NORA_Y05_Part_2_4927-5595.txt) |

The record spans November 7, 2021 through December 15, 2026. Three memories per day give 5,595 entries. The last part includes 39 extra days. Some daily routines repeat. The [checkpoint manifest](journal_manifest.json) lists exact dates and counts.

### Upload methods and command-line preview

Follow the two separate runs above so the manual reaches private chat before the canon and diaries enter the room. See the [uploader guide](../../uploader/README.md) for the reasons behind that sequence, private reflections, Mind Maps and speed comparisons, and the [technical reference](../../uploader/TECHNICAL_REFERENCE.md) for CLI options.

To preview the existing single-room package plan from the repository root, run:

```sh
python examples/run_package.py nora --user "Your Nomi.ai Name" --dry-run
```

The package runner currently places all twelve inputs in one destination. Use two separate uploads for the recommended sequence. Keep the original inputs and checkpoint for any upload already in progress.

The service manual describes NORA's story world. Her hardware, network features and maintenance procedures are narrative details. The package does not activate phone or device controls.

**Install the mind map manually.** Complete steps 4 and 5 after the room upload finishes.
