# Example audits

Three audits of the files in `samples/`. All brands and people are fictional. To check every quote, run:

```bash
python3 tools/check_audit.py examples.md
```

| Example | Shows |
|---|---|
| 1. Sleep gummies Reel | A sponsored post with a health claim and a hidden disclosure |
| 2. Office chair review | Content with no failures and two open questions |
| 3. Course sales page | An advertiser's page with testimonials, reviews, an expert and a seal |

---

# Audit: Sleep gummies Reel

**Artifact:** `samples/01-reel-sleep-gummies.txt`
**Standard:** 16 CFR Part 255, text current as of 2026-12-22
**Gate:** Endorsement, § 255.0(b). Rae is paid to share a personal view of the product (L8, L18).
**Result:** 4 pass, 6 fail, 0 need evidence, 8 not applicable

## Scorecard

| # | Provision | Verdict | Evidence |
|---|---|---|---|
| C1 | § 255.1(a) | PASS | L20: "The opinions and the twenty-minute estimate are Rae's own and are honest." |
| C2 | § 255.1(a), § 255.1(e) | FAIL | F1. The cure claim goes beyond Rae's own experience |
| C3 | § 255.1(b) | N/A | Rae speaks directly. No one is quoting or cutting Rae's words |
| C4 | § 255.1(b) | N/A | Rae is not presented as an expert or celebrity |
| C5 | § 255.1(c) | PASS | L19: "Rae has taken the gummies every night for seven weeks and still does." |
| C6 | § 255.1(d)(1), § 255.1(d)(2) | FAIL | F4 |
| C7 | § 255.1(g) | N/A | The only person shown is Rae (L9) |
| C8 | § 255.2(a) | FAIL | F1. NightNest has no proof for either sleep claim |
| C9 | § 255.2(b) | FAIL | F2 |
| C10 | § 255.2(c) | PASS | L9: "Rae holds the NightNest jar" Rae is an actual user (L19) and appears in both voice and picture |
| C11 | § 255.2(d) | N/A | No consumer reviews are shown or managed |
| C12 | § 255.3(a) | N/A | Rae claims no expertise |
| C13 | § 255.3(b) | N/A | Rae claims no expertise |
| C14 | § 255.4(a) | N/A | No organization endorses the product |
| C15 | § 255.5(a) | FAIL | F3. The connection is disclosed, but not clearly and conspicuously |
| C16 | § 255.5(a) | PASS | L14: "Thanks to NightNest for paying me to make this!" It says Rae was paid. Complete details are not required |
| C17 | § 255.0(f) | FAIL | F3 |
| C18 | § 255.6 | N/A | Addressed to a general adult audience (L7) |

## Findings

### F1. The Reel says the gummies cure insomnia, with no proof

- **Severity:** Critical
- **Checkpoints:** C2, C8
- **Where:** L11: "These gummies cure insomnia. If you can't sleep, you need them."
- **Standard:** § 255.2(a): "the advertiser must possess and rely upon adequate substantiation, including, when appropriate, competent and reliable scientific evidence"
- **Gap:** NightNest has no study showing the gummies help people sleep or treat insomnia (L21). The claim is also about everyone, not about Rae. § 255.1(h)(5) covers nearly the same facts, an influencer who says a lotion "cures eczema". The faster-sleep claim at L10 has the same proof problem for NightNest, even though Rae's own estimate is honest.
- **To comply:** Remove L11. Remove L10 too, unless NightNest obtains adequate proof that the gummies help people fall asleep faster.

### F2. One person's result is shown with no typical result

- **Severity:** Critical
- **Checkpoints:** C9
- **Where:** L10: "I fall asleep about twenty minutes faster than I used to."
- **Standard:** § 255.2(b): "If the advertiser does not have substantiation that the endorser's experience is representative of what consumers will generally achieve, the advertisement should clearly and conspicuously disclose the generally expected performance in the depicted circumstances"
- **Gap:** Falling asleep faster is the main reason to buy sleep gummies. The Reel gives no typical result, and NightNest has no data on one (L22).
- **To comply:** Remove L10, or collect the data and state `[the typical result]` in both voice and on-screen text. "Results not typical" would not be enough. See § 255.2(e)(2)(i)(A).

### F3. The paid disclosure is hidden behind "more"

- **Severity:** Major
- **Checkpoints:** C15, C17
- **Where:** L14: "CAPTION, visible only after tapping 'more'"
- **Standard:** § 255.0(g)(9)(ii): "If the endorsement is visible without having to click on the link labeled 'more,' but the disclosure is not visible without doing so, then the disclosure is not unavoidable and thus is not clear and conspicuous."
- **Gap:** Viewers see and hear the endorsement (L8 to L13) without seeing the disclosure. It also fails the channel test in § 255.0(f), because the endorsement is spoken and shown while the disclosure is only in the caption.
- **To comply:** Say it in the voiceover and show it as easy-to-read text on screen, for example "NightNest paid me to make this."

### F4. The brand gives no guidance and does no monitoring

- **Severity:** Minor
- **Checkpoints:** C6
- **Where:** L23: "NightNest gave Rae no guidance on claims or disclosure and does not review posts."
- **Standard:** § 255.1(d)(1): "Provide guidance to their endorsers on the need to ensure that their statements are not misleading and to disclose unexpected material connections"
- **Gap:** NightNest does neither this nor the monitoring in § 255.1(d)(2). This finding is for the brand, not Rae.
- **To comply:** Give endorsers written guidance on claims and disclosure, and check their posts.

## Questions to settle

None. The supplied facts decided every checkpoint.

## Limits

Severity levels are this auditor's own. The Guides are administrative interpretations, and this report is not legal advice.

---

# Audit: Office chair review

**Artifact:** `samples/02-chair-review.txt`
**Standard:** 16 CFR Part 255, text current as of 2026-12-22
**Gate:** Endorsement, § 255.0(b). Jo recommends a chair the maker sent free, with a commission on sales (L14, L19).
**Result:** 6 pass, 0 fail, 2 need evidence, 10 not applicable

## Scorecard

| # | Provision | Verdict | Evidence |
|---|---|---|---|
| C1 | § 255.1(a) | PASS | L21: "Every opinion in the video is Jo's own and is honest." |
| C2 | § 255.1(a), § 255.1(e) | NEEDS EVIDENCE | L13: "It holds up to 300 pounds." Jo repeats Fernhill's figure (L22). Whether it would be deceptive coming from Fernhill depends on proof not supplied |
| C3 | § 255.1(b) | N/A | Jo speaks directly. No one is quoting or cutting Jo's words |
| C4 | § 255.1(b) | N/A | Jo is not presented as an expert or celebrity |
| C5 | § 255.1(c) | PASS | L20: "Jo has used the chair every workday for three months." This supports L11 |
| C6 | § 255.1(d)(1), § 255.1(d)(2) | N/A | This audit covers the creator's video. These duties belong to Fernhill |
| C7 | § 255.1(g) | N/A | The only person shown is Jo (L10) |
| C8 | § 255.2(a) | NEEDS EVIDENCE | L13: "It holds up to 300 pounds." An objective claim with no test report supplied (L22). The comments on mesh and arm pads are taste and need no proof |
| C9 | § 255.2(b) | N/A | Jo reports no personal result on a key attribute, only taste (L11, L12) |
| C10 | § 255.2(c) | PASS | L10: "Jo sits in the chair at a desk." Jo is an actual user (L20) |
| C11 | § 255.2(d) | N/A | No consumer reviews are shown or managed |
| C12 | § 255.3(a) | N/A | Jo claims no expertise |
| C13 | § 255.3(b) | N/A | Jo claims no expertise |
| C14 | § 255.4(a) | N/A | No organization endorses the product |
| C15 | § 255.5(a) | PASS | L8: "Fernhill sent me this chair for free, and I earn a commission if you buy through my link." It is spoken first and shown on screen (L9) |
| C16 | § 255.5(a) | PASS | L9: "Free chair from Fernhill. I earn a commission on sales." It names both connections, and there are no others (L19) |
| C17 | § 255.0(f) | PASS | L9: "ON SCREEN for 8 seconds, large black text on a plain yellow bar" It is both spoken and shown before any opinion, and repeated in the description (L15) |
| C18 | § 255.6 | N/A | Addressed to a general adult audience (L7) |

## Findings

None.

## Questions to settle

1. **C2 and C8:** Does Fernhill have a test report supporting the 300-pound limit? If it does, both pass. If it does not, L13 is inconsistent with § 255.2(a).

## Limits

Severity levels are this auditor's own. The Guides are administrative interpretations, and this report is not legal advice.

---

# Audit: Course sales page

**Artifact:** `samples/03-course-sales-page.txt`
**Standard:** 16 CFR Part 255, text current as of 2026-12-22
**Gate:** Endorsement, § 255.0(b). The page promotes the course using the words of students, an expert and an organization (L10, L12, L14, L15).
**Result:** 3 pass, 11 fail, 3 need evidence, 1 not applicable

## Scorecard

| # | Provision | Verdict | Evidence |
|---|---|---|---|
| C1 | § 255.1(a) | NEEDS EVIDENCE | L14: "The best start a freelancer can get." It is not known whether Dr. Ortiz holds this view. Priya's and Marcus's statements were honest (L21) |
| C2 | § 255.1(a) | FAIL | F1. The page implies that beginners can expect $12,000 |
| C3 | § 255.1(b) | FAIL | F1 |
| C4 | § 255.1(b) | NEEDS EVIDENCE | L14: "Dr. Lena Ortiz, business professor" No date is given for the quote, or for the last check that it still holds |
| C5 | § 255.1(c) | PASS | L21: "Priya and Marcus are real students who finished the course" |
| C6 | § 255.1(d)(1), § 255.1(d)(2) | NEEDS EVIDENCE | L12: "Marcus got the course free in exchange for an honest review." No facts were given on guidance or monitoring |
| C7 | § 255.1(g) | FAIL | F3 |
| C8 | § 255.2(a) | FAIL | F2. LaunchLoop has no evidence that the course caused the income |
| C9 | § 255.2(b) | FAIL | F2 |
| C10 | § 255.2(c) | PASS | L21: "Priya and Marcus are real students" The photo is a separate problem, see C7 |
| C11 | § 255.2(d) | FAIL | F4, F5 |
| C12 | § 255.3(a) | FAIL | F6 |
| C13 | § 255.3(b) | FAIL | F6 |
| C14 | § 255.4(a) | FAIL | F7 |
| C15 | § 255.5(a) | FAIL | F7, F8. Marcus's free course is disclosed beside his quote (L12) |
| C16 | § 255.5(a) | PASS | L12: "Marcus got the course free in exchange for an honest review." This is the only connection the page discloses. The missing ones are under C15 |
| C17 | § 255.0(f) | FAIL | F2. The footer disclaimer fails. Marcus's disclosure, beside his quote, passes |
| C18 | § 255.6 | N/A | Addressed to adults (L7) |

## Findings

### F1. Priya's quote was cut in a way that changes its meaning

- **Severity:** Critical
- **Checkpoints:** C2, C3
- **Where:** L10: "I made $12,000 in my first month."
- **Standard:** § 255.1(b): "the endorsement may not be presented out of context or reworded so as to distort in any way the endorser's opinion or experience with the product"
- **Gap:** Priya's sentence went on: "after ten years of running an agency" (L20). The page drops that part under the headline "From zero to booked out" (L8), so an experienced owner reads as a beginner.
- **To comply:** Print the whole sentence, or remove the testimonial. The full quote would still need F2 fixed.

### F2. An unusual income is shown, and the disclaimer does not fix it

- **Severity:** Critical
- **Checkpoints:** C8, C9, C17
- **Where:** L16: "Results not typical."
- **Standard:** § 255.2(e)(2)(i)(A): "Neither disclosure adequately reduced the communication that the experiences depicted are generally representative."
- **Gap:** The median first-month income is $140 (L23), and the page shows $12,000 (L10). § 255.2(b) calls for the generally expected result, which is missing. The disclaimer is also small grey text in the footer, away from the claim. Separately, LaunchLoop has no evidence that the course caused Priya's income (L24), so § 255.2(a) is not met either.
- **To comply:** Remove the income claim. A typical-results line beside it, such as "The typical student earns $140 in their first month", would meet § 255.2(b) but not the proof required by § 255.2(a).

### F3. The photo misrepresents the endorser

- **Severity:** Critical
- **Checkpoints:** C7
- **Where:** L11: "a college student in a dorm room"
- **Standard:** § 255.1(g): "The use of an endorsement with the image or likeness of a person other than the actual endorser is deceptive if it misrepresents a material attribute of the endorser."
- **Gap:** The photo is a stock image and Priya is 46 (L22). Showing a student suggests that someone with little experience earned this. Experience matters to buyers who are new to freelancing (L7).
- **To comply:** Use Priya's own photo with permission, or no photo.

### F4. Low ratings are hidden from the displayed reviews

- **Severity:** Critical
- **Checkpoints:** C11
- **Where:** L9: "4.9 out of 5 from our students"
- **Standard:** § 255.2(e)(8)(i): "If the retailer chose to suppress or otherwise not publish any reviews with fewer than four stars or reviews that contain negative sentiments, the product pages would be misleading as to purchasers' actual opinions of the products."
- **Gap:** LaunchLoop does not publish reviews under four stars (L25), so the page does not reflect what students think.
- **To comply:** Publish all genuine reviews under one uniform policy, and base the rating on all of them.

### F5. Staff chose the "most helpful" review

- **Severity:** Critical
- **Checkpoints:** C11
- **Where:** L13: "REVIEW labeled 'Most helpful review'"
- **Standard:** § 255.2(e)(8)(iii): "If the initial review on each such page was selected by the retailer and was not selected as the most helpful review by other consumers, labeling it as the most helpful would be deceptive."
- **Gap:** Staff picked it, and visitors did not vote (L26).
- **To comply:** Remove the label, or let visitors vote and show the winner.

### F6. The expert is not an expert in this subject and never saw the course

- **Severity:** Critical
- **Checkpoints:** C12, C13
- **Where:** L14: "Dr. Lena Ortiz, business professor"
- **Standard:** § 255.3(a): "the endorser's qualifications must in fact give the endorser the expertise that the endorser is represented as possessing with respect to the endorsement"
- **Gap:** Dr. Ortiz teaches chemistry (L27). § 255.3(c)(1) gives a close parallel, a chemical engineer presented as an "engineer" who endorses a car. Dr. Ortiz has also not opened the course, so § 255.3(b) is not met.
- **To comply:** Remove the quote. Correcting the title alone would leave § 255.3(b) unmet.

### F7. The certifying board is run by the seller

- **Severity:** Critical
- **Checkpoints:** C14, C15
- **Where:** L15: "Certified by the National Freelance Standards Board"
- **Standard:** § 255.3(c)(3): "If the American Institute of Science is not such a bona fide independent testing organization (e.g., if it was established and operated by an automotive parts manufacturer), the endorsement would be deceptive."
- **Gap:** LaunchLoop created and runs the board, which has no other members and tests nothing (L28). There is no collective judgment, as § 255.4(a) requires, and the ownership is not disclosed.
- **To comply:** Remove the seal.

### F8. The expert's ownership stake is not disclosed

- **Severity:** Critical
- **Checkpoints:** C15
- **Where:** L14: "'The best start a freelancer can get.' Dr. Lena Ortiz, business professor"
- **Standard:** § 255.5(b)(4)(i): "Consumers are unlikely, however, to expect that an expert endorser like the physician receives a percentage of gross product sales or owns part of the company, and either of these facts would likely materially affect the credibility that consumers attach to the endorsement."
- **Gap:** Dr. Ortiz owns 2% of LaunchLoop (L27), and the page does not say so.
- **To comply:** Remove the quote, as in F6. Any future endorsement by an owner needs the stake stated beside it.

## Questions to settle

1. **C1:** Does Dr. Ortiz actually hold the view quoted at L14?
2. **C4:** When was the quote given, and when did LaunchLoop last confirm it?
3. **C6:** What guidance do reviewers like Marcus get, and who checks what they publish?

## Limits

Severity levels are this auditor's own. The Guides are administrative interpretations, and this report is not legal advice.
