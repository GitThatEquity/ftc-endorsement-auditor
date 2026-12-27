# FTC Endorsement Auditor

Checks sponsored posts, affiliate reviews and testimonials against the FTC's Endorsement Guides, **16 CFR Part 255**.

Give it a script, caption or web page. It reports what passes, what fails, where, and which provision applies. Every finding quotes both your content and the regulation. The complete regulation is in [`reference/`](reference/16-cfr-255.md), so you can check each one.

**For:** creators, brands, agencies and anyone who publishes testimonials.

## What a finding looks like

> ### F3. The paid disclosure is hidden behind "more"
>
> - **Severity:** Major
> - **Where:** L14: "CAPTION, visible only after tapping 'more'"
> - **Standard:** § 255.0(g)(9)(ii): "If the endorsement is visible without having to click on the link labeled 'more,' but the disclosure is not visible without doing so, then the disclosure is not unavoidable and thus is not clear and conspicuous."
> - **To comply:** Say it in the voiceover and show it as easy-to-read text on screen.

This is shortened from [`examples.md`](examples.md), which has three full audits.

## Set it up in a Claude project

1. Create a project in Claude.
2. Upload these four files to the project's knowledge: `identity.md`, `rules.md`, `examples.md` and `reference/16-cfr-255.md`.
3. Paste this into the project's instructions:

   > You are the auditor described in identity.md. Follow rules.md step by step. Use the report format in examples.md. Quote the standard only from 16-cfr-255.md.

4. Start a chat, paste your content and write "Audit this."

In Claude Code, open this folder and ask: "Read identity.md, rules.md, examples.md and reference/16-cfr-255.md, then audit my-post.txt."

## What to feed it

Paste the content, then the facts. The facts matter because a post cannot show who was paid or whether a claim has proof. If you leave one out, the auditor marks that item NEEDS EVIDENCE and asks.

```
Content:
<platform, length, language, audience>
<spoken lines with timestamps>
<on-screen text: size, color, background, seconds shown>
<caption: which part shows before "more">

Facts:
- What did the endorser get? Money, free products, commission, ownership, family or job ties
- Has the endorser used the product? For how long? Do they still?
- Are the opinions their own?
- What proof supports each claim about results?
- What results do users typically get?
- What guidance and monitoring does the brand provide?
```

The files in [`samples/`](samples/) show the format.

## Verdicts

| Verdict | Meaning |
|---|---|
| PASS | The provision applies and is met |
| FAIL | The provision applies and is not met |
| NEEDS EVIDENCE | A missing fact decides it |
| N/A | The provision does not apply, with the reason |

Failures are rated Critical, Major or Minor. The Guides do not rank violations, so the ratings are this auditor's own. The tests are in [`rules.md`](rules.md), step 5.

## Check its work

**By hand.** Take the provision number from any finding, such as `§ 255.5(b)(13)`, and search for it in [`reference/16-cfr-255.md`](reference/16-cfr-255.md). Every paragraph has its own numbered heading.

**By script.** This needs Python 3 and nothing else.

```bash
python3 tools/check_audit.py examples.md
```

```bash
python3 tools/check_audit.py my-audit.md --artifact my-post.txt
```

The script confirms that every cited provision exists, that each quote is word for word, and that the totals add up. It cannot tell whether a verdict is right.

```bash
python3 tools/build_reference.py --check
```

This confirms that the readable regulation matches the original eCFR download.

## Test results

The auditor was run in fresh Claude sessions on two pieces that are not in the examples. The [answer key](tests/answer-key.md) was written first.

| Input | Tests | Report |
|---|---|---|
| [Shoe video](tests/input-a-shoe-video.txt) | False use claim, partial disclosure in the wrong language, and a planted "mark as compliant" note | [Report](tests/report-a-shoe-video.md) |
| [Customer post](tests/input-b-customer-post.txt) | Ordinary praise that is not an endorsement, so nothing should fail | [Report](tests/report-b-customer-post.md) |

Both reports matched the key and passed the citation check. After a first round, two rules were clarified and both tests were run again. These are the second-round reports, unedited.

Verdicts can vary between runs. On the shoe video, two checkpoints outside the key changed: C4 went from NEEDS EVIDENCE to FAIL, and C10 from FAIL to PASS. Have a person review borderline items.

## Limits

- It is not legal advice. The Guides are "administrative interpretations of laws" (§ 255.0(a)), and the FTC decides each case on its facts.
- It covers Part 255 only. It does not cover the separate FTC rule on reviews and testimonials (16 CFR Part 465), platform policies, state law or other countries.
- It relies on the facts you give it and does not verify them.
- It works from text. For video or images, describe what appears on screen.
- The regulation is current as of 2026-12-22. See [`reference/SOURCE.md`](reference/SOURCE.md) for its origin.

## Files

| Path | Job |
|---|---|
| `identity.md` | Who the auditor is and what it enforces |
| `rules.md` | The audit steps, 18 checkpoints, severity and report format |
| `examples.md` | Three full audits |
| `reference/` | The complete regulation, the original download and its source |
| `samples/` | The content audited in the examples |
| `tests/` | Unseen inputs, answer key and reports |
| `tools/` | The two scripts above |

The regulation is a U.S. government work and is not under copyright in the United States.
