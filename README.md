# Git Congress

**A bill about organ transplants came back from the House as a government funding bill. Where did the original wording go?**

It didn’t vanish. The House rewrite of the **Charlotte Woodward Organ Transplant Discrimination Prevention Act (H.R. 1520)** put the transplant provisions in **Division G**. Below, you’ll find them, compare the two versions, then trace a sentence back to an earlier release. Same bill number, different text. That’s why this repository exists.

[**Start the walkthrough**](#set-up-once) · [**Browse the evidence**](catalog/releases.json) · [**See how we mirror Congress**](#how-the-paper-trail-is-built)

## What you’re looking at

**Git Congress is the paper trail. [Flock Congress](https://flock-congress.pages.dev/) is the map.** Flock shows a bill’s procedural steps. This repository preserves what a particular version actually said. You don’t need Flock or prior Git experience for the walkthrough. This is a **public pilot** (focused on war-related bills for now): you can browse the repository and open its official sources without a GitHub account. The examples are read-only; you won’t need to edit, commit, or push.

| Where | What’s there |
| --- | --- |
| **`main`** | The guide and [release catalog](catalog/releases.json). Find a bill, letter, or report and get the exact version, official source, and dates. |
| **`119th-congress/house-bill-1520-charlotte-woodward-organ-transplant-discrimination-prevention-act`** | One trail through this bill’s released versions. A *branch* is that trail; a *commit* is a saved checkpoint. The number 119 refers to the 119th U.S. Congress (2025–2026), not the bill number. |
| **`bill-text.txt`** | The reading copy at the same path in every version of a bill. Open an earlier checkpoint to see what it said then. Use `official-source.*` or the source link to check the original. |
| **`119th-congress/linked-documents`** | Letters and committee reports. A letter can ask Congress to change a bill. It isn’t itself a change to the bill. |
| **[Relationships](catalog/relationships.json)** and **[open questions](catalog/unverified.json)** | Compare named sections across documents; see where there isn’t enough evidence to fill a gap. |

## Set up once

Just browsing on GitHub? You don’t need to install anything. [Skip to the walkthrough](#one-bill-three-ways-to-read-it).

**New to GitHub?** Start with [GitHub’s short beginner video on cloning and branches](https://www.youtube.com/watch?v=g2XjJhrGGg4&t=16s). For this walkthrough, you only need the cloning part. You won’t be posting changes.

**GitHub Desktop:** [Download GitHub Desktop](https://github.com/apps/desktop) if you don’t have it. Then choose **File → Clone Repository → URL**, paste `https://github.com/angry-citizens-brigade/git_congress`, and clone. Click the **Current Branch** tab. Then search for `house-bill-1520-charlotte` and select the matching branch under `119th-congress/`. On the left-hand side of the window, click the **History** subtab, not **Changes**.

**Terminal:** From a folder where you want the local copy, run the first two lines. If you’ve already cloned in Desktop, open its repository folder in Terminal and skip those two lines. The third line gives the long file path a short nickname, `$bill`, for the rest of this session.

```sh
git clone https://github.com/angry-citizens-brigade/git_congress.git
cd git_congress
bill='119th-congress/house-bill-1520-charlotte-woodward-organ-transplant-discrimination-prevention-act/bill-text.txt'
```

## One bill, three ways to read it

![Illustrated walkthrough: open the House rewrite, compare Senate section 4 with House Division G section 104, and trace the heading and body to different releases.](docs/images/organ-funding-walkthrough.svg)

### 1. First time: Find the saved text

**Question:** Does the House funding version still contain the organ-transplant provisions?

**GitHub Desktop**

1. After you click **History**, the left sidebar lists the branch’s saved versions (commits). Click **House funding rewrite including Division G**.
2. To the right of the history list, click **`bill-text.txt`** in the list of changed files. The reading pane shows the lines this version added or removed. This is the change view, not the whole bill.
3. Click inside the right-hand change pane. Press **⌘F** on Mac or **Ctrl+F** on Windows (or use **Edit → Find**). Type `DIVISION G--CHARLOTTE WOODWARD` with two hyphens. Look for the added line marked **+**, with **4209** in the new-version line-number column. The heading wraps onto the next line. That’s where the House put the organ-transplant provisions, not where those provisions were first introduced.
4. In the same pane, search for `SEC. 104. PROHIBITION OF DISCRIMINATION.` and look for the added **+** line at **4276**. Read the lines below it to see the protection itself. If Find lands in the table of contents, move to the next match until the line number matches.

- **Terminal:** View the first lines of the saved version’s Section 104. `git show COMMIT:PATH` is like opening a file from a saved checkpoint, without switching branches.

```sh
git --no-pager show "7fdb8d5:$bill" | sed -n '4276,4283p'
```

**What you’ll see:** `SEC. 104. PROHIBITION OF DISCRIMINATION.` The funding rewrite still contains the transplant language. Check the [official House text](https://www.govinfo.gov/content/pkg/BILLS-119hr1520eah/html/BILLS-119hr1520eah.htm). This proves what was in the House version, not that the Senate accepted it or that it became law.

### 2. Intermediate: Compare before and after

**Question:** Did the House add an entirely different transplant policy, or give earlier text a new home?

- **Desktop:** Select **House funding rewrite including Division G** in **History**, then click `bill-text.txt`. This compares the House rewrite with its parent, the Senate snapshot. Find `SEC. 104. PROHIBITION OF DISCRIMINATION.` in the right-hand pane and look at what the commit added under Division G.
- **Terminal:** `git diff BEFORE AFTER -- PATH` compares two checkpoints. For a quick read, compare the same eight lines from each.

```sh
git --no-pager diff --shortstat 3071809 7fdb8d5 -- "$bill"
git --no-pager show "3071809:$bill" | sed -n '94,101p'
git --no-pager show "7fdb8d5:$bill" | sed -n '4276,4283p'
```

**What you’ll see:** The overall rewrite is huge: 4,513 inserted lines and 30 deleted lines in this reading copy. Yet the opening of §4 is still recognizable inside §104. A big diff doesn’t mean every provision is new. [Compare full versions on GitHub](https://github.com/angry-citizens-brigade/git_congress/compare/3071809024e85ae074f5b2ab42cb961faeecdd55...7fdb8d54935d0cd7d1eba05e70d2d340dcca2467).

### 3. Power user: Trace the wording, not just the heading

**Question:** Which saved release accounts for the heading, and which for the wording underneath?

- **Desktop → Terminal:** Use **History** to confirm you have the House checkpoint. In Desktop’s **Repository** menu, open the repository in the command line. Desktop’s History panel shows patches; for this movement-aware line trace, run the command below. Set `bill` again if this opened a new shell.
- **Terminal:** `blame` assigns one commit to each selected line. `-L` picks the lines to inspect; `-M` asks Git to look for text moved within the file.

```sh
git --no-pager blame -M -L 4276,4284 7fdb8d5 -- "$bill"
```

| House file line(s) | Release Git traces to |
| --- | --- |
| 4276, the new §104 heading | `7fdb8d54` · House funding rewrite |
| 4278–4283, the opening body of §104 | `30718090` · Senate-passed transplant amendment |
| 4284, the next line of the body | `4b711c5b` · introduced House bill |

**The aha:** The heading is from December’s funding rewrite; the words beneath it point back to two earlier releases. **A new section number isn’t necessarily new policy.** Git shows where wording turns up in these saved versions. It doesn’t prove who typed it, who asked for it, or who voted for it. [More on Git blame](https://git-scm.com/docs/git-blame).

## How the paper trail is built

1. **Find the official release, then work backward.** Use [Flock Congress](https://flock-congress.pages.dev/) to find the event; verify exact wording and status with the official record. Check earlier versions, referrals, proposals, and votes. Record missing history rather than filling it in by inference.
2. **Save the original and a comparison copy.** Keep the raw official file and its SHA-256 checksum. Use plain text for Git diffs and line-by-line attribution. An imported PDF must have a checked text companion; use reviewed OCR or transcription when it has no usable text layer. The [PDF rules](docs/pilot.md#pdf-releases) explain the difference between source and comparison commits.
3. **Record who released it and when.** The Git author marked **[mirror]** is the releasing chamber, committee, or office, not necessarily the writer. A committee roster is not a list of yes votes or coauthors. The importer is the Git committer. **Retrieved at / Retrieved by** record when and by whom the file was fetched. A date-only record has no known release time; Git’s noon UTC placeholder is not evidence.
4. **Keep procedure separate from the text.** A proposed amendment is like a pull request. Adoption is like approval to merge into that chamber’s working version; only mirror an actual text merge when the adoption, base, and resulting text are verified. Between unrelated branches, link the exact two sections. Don’t create a Git merge to imply ancestry that the records don’t establish.
5. **Correct the record without moving old links.** Append a correction pointing to the prior commit and stable release ID. A corrected official edition is a new release; a repaired extraction is a mirror correction.

See the [pilot notes](docs/pilot.md) for coverage and the [repository rules for agents](AGENTS.md) before contributing.

## Browser-only reference

No install is needed for these links. Open the [House Division G heading](https://github.com/angry-citizens-brigade/git_congress/blob/7fdb8d54935d0cd7d1eba05e70d2d340dcca2467/119th-congress/house-bill-1520-charlotte-woodward-organ-transplant-discrimination-prevention-act/bill-text.txt#L4209-L4215) or [House Division G, Section 104](https://github.com/angry-citizens-brigade/git_congress/blob/7fdb8d54935d0cd7d1eba05e70d2d340dcca2467/119th-congress/house-bill-1520-charlotte-woodward-organ-transplant-discrimination-prevention-act/bill-text.txt#L4276-L4283). For a side-by-side check, open [Senate Section 4](https://github.com/angry-citizens-brigade/git_congress/blob/3071809024e85ae074f5b2ab42cb961faeecdd55/119th-congress/house-bill-1520-charlotte-woodward-organ-transplant-discrimination-prevention-act/bill-text.txt#L94-L101) in another tab.
