# 📄 Download the full article — PDF

[![Download PDF](https://img.shields.io/badge/Download-PDF-red?style=for-the-badge)](https://github.com/rtmalikian/federated-learning-fedbiomed/raw/main/week6-federated-learning.pdf)

**[Click here to download the PDF](https://github.com/rtmalikian/federated-learning-fedbiomed/raw/main/week6-federated-learning.pdf)**

One click, no sign-up, no paywall.

# Federated learning without moving patient data: what eight pull requests to Fed-BioMed show about the reliability work underneath the promise

Raphael T. Malikian, MBBS, BSc, family medicine residency, Independent Researcher, Palmdale, California, USA. Email: rtmalikian@gmail.com. ORCID: [0009-0008-4326-4205](https://orcid.org/0009-0008-4326-4205). GitHub: github.com/rtmalikian.

Article page: https://rtmalikian.github.io/federated-learning-fedbiomed/

Zenodo preprint, version 3 published 30 December 2026. Version DOI: [10.5281/zenodo.25814487](https://doi.org/10.5281/zenodo.25814487). All-versions DOI: [10.5281/zenodo.25577511](https://doi.org/10.5281/zenodo.25577511). Record: https://zenodo.org/records/25814487. First Contact. 2026;1(3):488–501. Licence: CC BY 4.0.

## Summary

**Background.** Federated learning trains models across hospitals without moving raw patient records: raw records stay on site by design, but model updates do leave the site and can in principle reveal information about training data, and this study does not test that.

**Methods.** This empirical case study analyses eight pull requests to Fed-BioMed, extracted from GitHub on 18 November 2026. Merged fixes were checked against releases.

**Results.** Three of the 8 pull requests were merged. The 8 requests collapse to 6 distinct fixes: 3 concern handles or sockets (2 close a genuine resource leak, 1 removes redundant close calls); 2 fix error messages; 1 fixes a data-format crash. For the log-handle leak, accumulation is unproven. The merged fixes total 25 additions and 34 deletions; only one changes runtime behaviour. All three shipped in Fed-BioMed v6.4.0.

**Conclusions.** No federation was run, no node was deployed, no failure was observed, and no clinic was studied, so this paper claims nothing about node failure rates, patient outcomes, or participation rates. Keeping a node alive is a precondition for federation to work at all; it does not by itself make the model updates the node sends private.

---

## Key numbers

- Condensed two-column journal version 3: 14 pages, First Contact 2026;1(3):488–501.
- Manuscript source: 9,074 words including references and appendices.
- Version DOI 10.5281/zenodo.25814487; licence CC BY 4.0, open access.

## Files in this repo

- CITATION.cff
- LICENSE
- README.md
- extraction-summary.md
- figures
- index.html
- week6-federated-learning.md
- week6-federated-learning.pdf
- week6_pr_dataset.csv
- figures/Figure-1.png
- figures/Figure-2.png

## Citation

Malikian RT. Federated learning without moving patient data: what eight pull requests to Fed-BioMed show about the reliability work underneath the promise. First Contact. 2026;1(3):488–501. Preprint. Zenodo. Version DOI: 10.5281/zenodo.25814487. All-versions DOI: 10.5281/zenodo.25577511.

## Version history

- Version 3 (30 December 2026): condensed corrected version; redundant and personal material removed, main text shortened to journal length, two-column journal format. Scientific findings and conclusions unchanged. Version DOI: 10.5281/zenodo.25814487.
- Earlier version DOI: 10.5281/zenodo.25812770.

## Licence

CC BY 4.0. See LICENSE.

---

# Full article text

# Federated learning without moving patient data: what eight pull requests to Fed-BioMed show about the reliability work underneath the promise

**Running head:** FEDERATED LEARNING WITHOUT MOVING PATIENT DATA

**Author:** Raphael T. Malikian, MBBS BSc (Hons)

**Affiliation:** Independent Researcher, Palmdale, California, USA

**Corresponding author:** Raphael T. Malikian. Email: rtmalikian@gmail.com. GitHub: github.com/rtmalikian

**ORCID:** 0009-0008-4326-4205

**Article type:** Empirical case study: retrospective analysis of open-source contributions

**Keywords:** federated learning; Fed-BioMed; open-source software; software reliability; resource leak; health data privacy

---

## Abstract

**Background.** Federated learning trains models across hospitals without moving raw patient records: raw records stay on site by design, but model updates do leave the site and can in principle reveal information about training data, and this study does not test that.

**Methods.** This empirical case study analyses eight pull requests to Fed-BioMed, extracted from GitHub on 18 November 2026. Merged fixes were checked against releases.

**Results.** Three of the 8 pull requests were merged. The 8 requests collapse to 6 distinct fixes: 3 concern handles or sockets (2 close a genuine resource leak, 1 removes redundant close calls); 2 fix error messages; 1 fixes a data-format crash. For the log-handle leak, accumulation is unproven. The merged fixes total 25 additions and 34 deletions; only one changes runtime behaviour. All three shipped in Fed-BioMed v6.4.0.

**Conclusions.** No federation was run, no node was deployed, no failure was observed, and no clinic was studied, so this paper claims nothing about node failure rates, patient outcomes, or participation rates. Keeping a node alive is a precondition for federation to work at all; it does not by itself make the model updates the node sends private.

---

## 1. Introduction

Patient data sits in silos. A hospital holds its own records, a clinic holds its own, and the law keeps them apart. Machine learning wants the opposite: one large pool of data, in one place, to train on. Federated learning resolves that tension by moving the model instead of the data. Each site trains locally, sends only model updates to a central server, and receives back a consensus model [1].

The medical evidence for the idea is now solid. Sheller and colleagues ran federated learning across 10 institutions on brain tumour segmentation and reached 99% of the model quality achieved with centralised data [4]. Dayan and colleagues trained a model called EXAM across 20 institutes on 16,148 symptomatic COVID-19 cases, predicting future oxygen needs from vital signs, laboratory data, and chest X-rays, with an average area under the curve above 0.92, a 16% improvement in average area under the curve over single-site models, and a 38% increase in generalisability [5]. A systematic review of federated learning for biomedical data found 13 studies, most in oncology and radiology [8].

That is the promise. The plumbing underneath it is a different story, and it is the story this paper tells. Fed-BioMed is an open-source framework built for exactly this setting: collaborative learning for biomedical research, developed at Inria in France, with a design aimed at real hospital networks rather than laboratory demos [12][13].

The pattern in those 8 requests is the paper's central observation. Three of the 6 distinct fixes concern handles or sockets: two close a genuine leak, and one removes close calls that could not leak. Two fix error messages. One fixes a data-format crash. None touches the learning algorithm (aggregation, optimiser, or model code). None changes a model. The work is not about making federated learning smarter.

That matters for a small clinic, as a hypothesis: a practice without a site reliability team may have nobody who can read a log file and restart a service. If a node then dies silently, the clinic drops out of the federation and its patients stop being represented in the model. No clinic, node, or dropout was observed here; Section 5.1 sets out the study that would test that dropout-to-bias chain.

One scope line belongs here, because a patient reader should not misread it. The failure described in this paper is a failure of the federated-learning node, which is research participation. It is not a failure of clinical systems, and the paper makes no claim about appointments, records, or care delivery.

### 1.1 Purpose of the paper

This paper examines federated learning without moving patient data through one empirical case: 8 pull requests to a single repository, Fed-BioMed. The paper states that size at once, because the size limits what it can claim.

The paper asks three questions.

**RQ1.** What did the Fed-BioMed contribution record show, in concrete fixes and code, and how much of it was merged?

**RQ2.** What did the eight fixes touch, in code, and what does that touching suggest about where a first reader meets the framework?

**RQ3.** What did the maintainers actually say and do about each fix, including the ones that did not merge, and what does that show about contributing reliability fixes to a research framework?

## 2. Methods

### 2.1 Data source and extraction

Data came from the GitHub REST API on 18 November 2026, through the rate-limited wrapper `gh-api-throttled`, with calls run one at a time. A repository name-matching check (Section 3.1) ran first; the search restricted to repository fedbiomed/fedbiomed returned 8 pull requests. That 8 is the study's empirical base.

Each of the 8 pull requests was then fetched in full through the pull request API, which gives the merged flag, merge date, creation and closure dates, additions, deletions, changed-file count, commit count, and body text. The file list for each request came from the files API, which gives the filename and the line counts per file.

In a second pass on the same day, the record was completed with the endpoints the first pass had missed: issue comments (12 in total), review comments (1), reviews (5 in total), and timelines for all 8 requests, the linked issues #1799 and #1724, pull request #1741, and the releases and tags. The snapshot is deposited with this paper as raw API JSON; the full deposited-file inventory and dataset column definitions are in Appendix A.

### 2.2 Coding and counting

Pull requests were coded by fix theme from their titles and bodies, with the file lists as a check. A request counts as merged when the API reports `merged: true` with a merge date; a request closed with `merged: false` counts as closed unmerged. Two requests count as a duplicate pair when they carry the same fix for the same linked issue and the later one states or shows the same change. A bundled request, one that carries two distinct fixes, is not a duplicate pair: its halves are counted separately, and each half is matched to the request that supersedes it. The coding is single-author coding: the coder is the author of the pull requests. No second coder exists, and the paper states that limit plainly. Theme counts should be read as the author's own classification of his own work, not as an independent judgement.

The codebook has five mutually exclusive categories. Each distinct fix is assigned once, by the primary problem stated in its pull request body. Secondary effects are noted in the assignment table and are not counted a second time.

**Resource leak:** a failure path leaves a descriptor, socket, or handle open. **Handle hygiene:** redundant close calls removed where a context manager already closes the file. **Error-message legibility:** a message printed in an unusable form, such as an enum name for a code string. **Error masking:** one error hides the real fault. **Data-format crash:** an input shape the pipeline should accept is rejected at initialisation.

Table 3 (Appendix B) gives the assignment. The six distinct fixes are labelled A to F, and those labels are used in Table 2.

On that codebook, the headline is: 3 of the 6 distinct fixes concern handles or sockets (2 resource leaks and 1 handle-hygiene cleanup), 2 concern error text (1 legibility, 1 masking), and 1 is a data-format crash.

Line counts are reported as the API reports them, with one distortion named and handled. Pull request #1808 adds 682 lines and deletes none, because its diff adds `fedbiomed/node/node_pm.py` as a new file on that branch.

### 2.3 Literature position

The literature position in Section 1 comes from peer-reviewed sources and one arXiv framework paper, each checked against its source before writing. The Fed-BioMed framework paper is a 2023 arXiv report by its Inria authors [12], with the earlier frontend framework paper in a 2020 MICCAI workshop volume [13]. No database search with pre-set inclusion criteria was run, because this paper is a retrospective analysis of a contribution record, not a review. The cited literature frames the record; it is not the study's data.

### 2.4 Ethics and reporting

This study used public software records only. It involved no patient data, no clinical records, and no private messages. No third party's personal data were extracted: the dataset contains only the eight public pull requests analysed here and public repository metadata. It makes no clinical recommendation to any reader, and no trial, review, or observational reporting checklist fits a retrospective software-record analysis.

## 3. Results

### 3.1 The Fed-BioMed set in numbers

The Fed-BioMed set held 8 pull requests at extraction on 18 November 2026: 3 merged, 5 closed unmerged, and none open (Table 1). The search rule was matching by repository and framework name, not by substring: the names checked were federat, fedbiomed, flower, pysyft, fate, openfl, flare, substra, and fedml, against repository names and titles. The only non-Fed-BioMed hits were substring false positives, excluded under the name-matching rule, so Fed-BioMed was the only federated-learning repository in the set.

**Table 1.** The Fed-BioMed record at extraction, 18 November 2026.

| Item | Count or value |
|---|---|
| Pull requests to fedbiomed/fedbiomed | 8 |
| Fed-BioMed pull requests merged | 3 (37.5%; Wilson 95% interval 13.7 to 69.4%) |
| Fed-BioMed pull requests closed unmerged | 5 (62.5%) |
| Fed-BioMed pull requests open | 0 |
| Distinct fixes in the Fed-BioMed set | 6 |
| Fed-BioMed repository created | 30 May 2023 |
| Fed-BioMed stars / forks / open issues | 93 / 20 / 223 |
| Fed-BioMed language | Python |

### 3.2 The eight pull requests

All 8 Fed-BioMed pull requests were created between 19 and 29 June 2026, and all 8 were closed by 14 September 2026. Seven of the 8 were created on a single day, 19 June 2026, in the space of about 11 hours (00:11:06 to 11:05:30 UTC). Three were merged: #1803 on 29 June, #1819 on 1 July, and #1806 on 16 July.

::: {.keep-together}
![Figure 1](figures/Figure-1.png)

**Figure 1.** Fed-BioMed pull requests: created to closed, 19 June to 14 September 2026 (n = 8). Seven of the 8 were created on 19 June 2026. Green bars are merged (n = 3); red bars are closed unmerged (n = 5).

:::

::: {.keep-together}
**Table 2.** The eight Fed-BioMed pull requests, 19 June to 14 September 2026. The "+ / -" column gives additions / deletions as reported by the GitHub API. "Distinct fix" uses the codebook labels A to F in Table 3. The dagger marks the line-count artefact explained in the text.

| PR | Fix, in one line | Distinct fix | Created | Closed | Merged | Files | + / - |
|---|---|---|---|---|---|---|---|
| #1800 | Dict-of-tensors crash in the format conversion pipeline | F | 19 Jun 2026 | 29 Jun 2026 | No | 3 | +31 / -8 |
| #1803 | Missing `.value` on an error enum in transport f-strings | C | 19 Jun 2026 | 29 Jun 2026 | Yes | 3 | +11 / -11 |
| #1804 | `UnboundLocalError` masking a file-open error in `configure_peer.py` | D | 19 Jun 2026 | 14 Sep 2026 | No | 1 | +19 / -18 |
| #1806 | Socket leak on connection failure in `is_server_alive()` | A | 19 Jun 2026 | 16 Jul 2026 | Yes | 1 | +13 / -12 |
| #1808 | Log file handle leak when `Popen` fails in `start()` | B | 19 Jun 2026 | 19 Jun 2026 | No | 1 | +682 / 0 † |
| #1809 | Log file handle leak when `Popen` fails in `start()` | B | 19 Jun 2026 | 29 Jun 2026 | No | 1 | +20 / -15 |
| #1811 | Bundle: log-handle fix as in #1809, plus redundant `f.close()` and certificate message fix as in #1819 | B + E | 19 Jun 2026 | 29 Jun 2026 | No | 4 | +21 / -21 |
| #1819 | Redundant `f.close()` in `with` blocks; misleading certificate error message | E | 29 Jun 2026 | 1 Jul 2026 | Yes | 5 | +1 / -11 |
:::

† #1808 adds 682 lines because its diff adds `fedbiomed/node/node_pm.py` as a new file on that branch. It is not 682 lines of fix.

The 8 requests collapse to 6 distinct fixes, through one true duplicate pair and one bundled request. Pull request #1808 and #1809 carry the same log-handle fix (fix B) for the same linked issue (#1807), and three requests carry that fix in all (#1808, #1809, #1811). #1811 and #1819 are not a second duplicate pair: #1811 bundles two fixes, and #1819 carries only one of them. Where the paper says "6 distinct fixes", the denominator is 6.

Line counts show how small the merged work is. The 3 merged requests total 25 additions and 34 deletions across 9 file changes (8 distinct files, including 2 test files): `fedbiomed/transport/client.py` appears in both #1803 and #1806. Only one of the three merged fixes changes runtime behaviour: #1806, the socket close. #1803 changes display text, and #1819 removes redundant close calls and changes a message string. Excluding #1808, the unmerged fixes total 91 additions and 62 deletions.

::: {.keep-together}
![Figure 2](figures/Figure-2.png)

**Figure 2.** Lines changed per Fed-BioMed pull request, excluding the #1808 artefact (n = 7 shown; #1808 annotated). Green bars are additions, red bars are deletions.

:::

### 3.3 What the fixes were

Three of the 6 distinct fixes concern handles or sockets, 2 concern error text, and 1 concerns a data-format crash. Table 4 classifies each fix by failure visibility: whether a failure is silent, loud at start-up, or cosmetic. The fixes, in the order they were opened, are as follows.

**Table 4.** Failure visibility of the six distinct fixes. "Silent" means the fault degrades the node without raising an error the operator can see. "Loud" means the fault stops the node with a visible error.

| Fix | Visibility | What the operator would see |
|---|---|---|
| A. Socket leak (#1806) | Silent degradation | Nothing. The function returns `False` as designed while descriptors drain. |
| B. Log-handle leak (#1808/#1809) | Loud at start-up | A visible error: the process fails to start, and the operating system reclaims the one leaked handle when the process exits. |
| C. Enum error code (#1803) | Cosmetic | A message that prints `ErrorNumbers.FB628` instead of the code string. |
| D. Masked file-open error (#1804) | Loud but misleading | `UnboundLocalError` in place of the real file-open error. |
| E. Redundant close (#1811/#1819) | Cosmetic | No visible change, except the corrected certificate message. |
| F. Dict-of-tensors crash (#1800) | Loud at start-up | A named error code, `FB632`, at `DataManager` initialisation. |

**The socket leak (fix A, #1806, merged 16 July 2026).** In `fedbiomed/transport/client.py`, the function `is_server_alive()` creates a socket and tries to connect to the researcher server. When the connection raises a socket error, the function returned `False` without closing the socket. The function runs in a retry loop during researcher connection, through `_call_researcher()`, as described in the pull request body: the deposited snapshots contain only the changed file, so the call site itself was not checked from the materials. The fix closes the socket on the failure path. No test file was touched, and no test run is in the record for this fix.

**The log-handle leak (fix B, #1808/#1809, closed unmerged).** In `fedbiomed/node/node_pm.py`, the `start()` method opens a log file for subprocess output before calling `subprocess.Popen()`. If `Popen` raises, for example when the executable is not found or permissions fail, the file handle is never closed, because the close call sits on the happy path only. The fix wraps the call so the handle closes before the exception is re-raised. That is a loud, diagnosable, one-handle event, not a slow drain. It only becomes a leak that matters if a supervisor retries `start()` in a loop while the process stays alive, a behaviour the paper neither asserts nor evidences. Fix B is therefore a sound one-handle hygiene fix, and it does not belong in the "node dies silently" framing.

**The error-code fix (fix C, #1803, merged 29 June 2026).** In the `fedbiomed/transport/` module, 11 error messages used `{ErrorNumbers.FB628}` in f-strings instead of `{ErrorNumbers.FB628.value}`. As described in the pull request body, the message printed the enum representation `ErrorNumbers.FB628` instead of the code string `FB628: Communication error`. The fix changed 3 files, 11 additions and 11 deletions, and was merged 10 days after creation. The corrected message names the failure, `FB628: Communication error`, without telling the operator what to do next: retry, check the network, restart the node, or contact the researcher. Readability improved; actionability was not demonstrated, and no corrected message in this set carries a next step.

**The masked error (fix D, #1804, closed unmerged 14 September 2026).** In `save_config_file()` in `configure_peer.py`, the error message references `{f_template}`, the variable being assigned by the `open()` call that just failed. When `open()` raises, `f_template` is never assigned, so the error handler itself raises `UnboundLocalError`, hiding the real file-open error. The file is a VPN server peer-configuration script inside a Docker build context, not part of the `fedbiomed` Python package and not node runtime code. It is run by whoever builds the VPN server image, at image build or peer setup time. Reviewer srcansiz asked for changes on 29 June, in a review comment on the file: `run_drop_priv` is not a context manager, so the `with` line would fail, and the change had to be tested and validated.

**The redundant close (fix E, #1811/#1819, merged 1 July 2026).** Three Python files called `f.close()` inside `with` blocks, where the context manager already closes the file. The same request fixed a misleading error message in `certificate_manager.py`, which said "Can not write public key" when it was writing the certificate PEM file. The merged version, #1819, changed 5 files, 1 addition and 11 deletions, and was merged about 1.6 days after creation, the fastest merge in the set. No test run is in the record for this fix, only the test-file edits.

**The multimodal crash (fix F, #1800, closed unmerged).** When a PyTorch dataset returns a dictionary of differently shaped tensors, for example an ECG tensor of shape 12 by 500 alongside a CT tensor of shape 1 by 64 by 64 by 64, the format conversion pipeline crashed with `FB632: Unable to perform type conversion` during `DataManager` initialisation, as reported in the pull request body. Maintainer leonard2103 closed it on 29 June, writing that issue #1799 concerned specifically `CustomDataset` and was handled with pull request #1741. Issue #1724, reported by YFrisch on 20 April 2026, was a real user report of the same crash on a real multimodal dataset, an ECG at 12 by 500 next to a CT at 1 by 64 by 64 by 64. Pull request #1741, by mvesin, "Add support for multi-modal data or target in CustomDataset", merged 7 May 2026 (257 additions, 19 deletions, 4 files), added dict support to `CustomDataset` only, with unit tests and notebook testing. In the two surviving files, no dict handling exists. In current `_image_label_dataset.py`, the TORCH converter still calls `torch.tensor(x)` for non-image input, which fails on a dict. What the check could not settle: where the old `_native_dataset.py` converter went, whether some other path now accepts dicts, and whether the crash reproduces on a run, because no code was executed and no test suite was run.

By module, the transport code carries two of the distinct fixes and the node, configuration, dataset, and common utilities one each. Per-fix record detail not repeated here, including review history and the current-code check, is in Appendix C.

**Release status.** All three merged fixes shipped in Fed-BioMed v6.4.0, released 4 August 2026, verified by the compare API against each merge commit (#1803 `4064fdde`, #1806 `c70978ab`, #1819 `1ae5e7f9`): all three are ancestors of v6.4.0, and none was in v6.3.3 (7 July 2026). A clinic installing v6.4.0 or later has all three fixes, and all three are in the current release v6.5.0 (6 November 2026). The unmerged fixes are in no release. The fault claims in this paper are scoped to the June 2026 code the requests were written against, except where the current-code check above says otherwise.

### 3.4 The merge pattern

Three of the 8 pull requests were merged (37.5%; interval in Table 1). With 8 requests, one more merge would move the rate by 12.5 points, so the interval is wide and the paper presents no comparison rate as a finding.

What the pattern does show is timing, and the timing splits by who closed what. The two fastest outcomes were author-superseded closures and a cleaned-up resubmission, not review speed: #1808 closed in 13 minutes 28 seconds because the author superseded it himself with #1809, and #1819 merged in about 1.6 days as a cleaned-up resubmission of #1811. The slowest was #1804, open 87 days and then closed unmerged after a maintainer asked for a full setup test the author could not run for him. The socket leak, the one behavioural fix in the set, took 27 days to merge, the longest time to merge among the three merged requests. That is consistent with a single review session clearing the queue, but it is equally consistent with maintainers bulk-closing low-priority requests or a stale-request sweep, and two of the three 29 June closures were the contributor's own withdrawals (#1809, #1811), not maintainer decisions.


## 4. Discussion

### 4.1 The literature proves the idea; the record shows the work

The published literature and the maintenance record describe two different federated learning systems: the literature a learning paradigm [4][5], the record a software system, as read in June 2026. In that code, a socket went unclosed on a failed connection. A log file stayed open when a process failed to start. An error message printed an enum name instead of a code. A dataset with two tensor shapes was rejected at initialisation.

FLamby's first results show federated strategies falling short of pooled-data performance on most of its 7 healthcare datasets [9]. That is a methods result, and it is honest. The record in this paper shows the other half of the same gap: even when the method works, the node that runs it has to survive a bad network week. The socket leak in #1806 is the clearest case, and it needs numbers the record does not contain. `is_server_alive()` runs in a retry loop, as described in the pull request body. A researcher server that goes down would leak one socket per call while retries continue. That arithmetic is not a measurement. It shows that "a bad network day" and "a Friday evening" pick one timeline without saying which, and this paper cannot say which timeline applies to a real Fed-BioMed node. What can be said is conditional: if retries continue unchecked while the researcher is down, the node would exhaust its descriptors, and the failure would be silent, because the function returns `False` as designed. No error is raised.

### 4.2 Small failures, and why they cluster in the plumbing

Three of the 6 distinct fixes concern handles or sockets, 2 concern error text, and 1 concerns a data-format crash, and none touches the learning algorithm. That clustering is the paper's second claim, and it needs a careful reading. One reading is that the learning code is in good shape and the plumbing is where the bugs live. A kinder reading, and the one this paper adopts, is that the plumbing is where a single outside contributor can see the bugs. The learning algorithm is the part the maintainers know best and test hardest. That selection mechanism is stated wherever the clustering is interpreted in this paper: seven of the eight requests came out of one reading session on one day, the contributor chose which issues to fix, and there is no denominator of framework failures, no census of Fed-BioMed's 223 open issues, and no baseline rate of handle or error-path fixes in ordinary open-source churn. Resource leaks, redundant closes, and unreadable error strings are the commonest findings in any first-pass code review of any Python project.

Software aging research gives this clustering a name and a mechanism. Systems that run for a long time degrade as error conditions accumulate and operating system resources drain away, and the countermeasures are to remove the fault, retry the operation, replicate the service, or rejuvenate the process by restarting it with a clean state [14]. Federated learning nodes are long-running systems by design. They sit in hospitals, wait for the researcher, retry when the researcher is down, and hold files and sockets open while they do. The fixes in this paper are, in that vocabulary, fault removal: close the socket, close the handle, print the code. That is the specific failure mode this record documents, in code, and it is worth naming plainly: a retry loop without cleanup turns a transient outage into a permanent one, if the retry interval is short enough. Whether restarting a Fed-BioMed node is safe, quick, or state-preserving is not in the record: the paper does not know whether a restarted node rejoins cleanly, loses training progress, needs re-authentication or certificate steps, or needs the researcher server to be up.

The error-message fixes belong in the same story, with a limit stated. When #1803 printed `ErrorNumbers.FB628` instead of `FB628: Communication error`, the person reading the log had to know the enum to know what failed. When #1804 raised `UnboundLocalError` instead of the file-open error, the person reading the log was sent to the wrong line entirely. A research lab with the source code open can work around both. Error messages are the interface between the framework and the person who keeps it running, and in a small practice that person is not a developer.

### 4.3 The one data fix, and what it says about real hospitals

The single data-format fix, #1800, is the only request in the set that names a clinical data shape. Multimodal data is not an edge case in a hospital; a dataset that cannot hold an ECG and a scan together cannot carry the hospital's data into a federation. That much is the hypothesis. What the record actually shows is narrower. #1800 targeted the other paths, and the maintainer closed it as superseded in its stated scope. The current-code check in Appendix C found no dict handling in the two surviving files it examined, but it also found the module restructured and the third file gone, and it ran no code. So the paper cannot say the fault is live, and it cannot say it is fixed.

### 4.4 What the merge pattern does and does not show

What the pattern does not show is equally important. It does not show that unmerged fixes were wrong. It does not show that merged fixes were the most important ones. And it does not show a field-wide rate. Eight requests to one repository cannot support a claim about federated learning projects in general, and the paper makes none.

### 4.5 Limitations, bias by bias

Each paragraph names one bias, the design choice it comes from, and the direction it pushes the result.

**Single-author coding.** The coder is the author of the pull requests. The direction is toward the author's own framing of his work: theme counts reflect how the author describes his fixes, not an independent judgement.

**Small sample.** Eight pull requests to one repository, created across 11 days, seven of them in a single day, cannot support a field-wide claim. The direction is toward overstating a pattern that may be a property of one contributor's single reading session rather than of the framework.

**Maintainer voice.** Comments, reviews, and timelines for all 8 requests were fetched and are reported in Appendix C; why #1804 closed silently on 14 September, and why no maintainer replied after 2 July, remains unknown.

**Survivor bias in the merged set.** The 3 merged fixes are the ones the maintainers accepted, which may reflect fit with the project's roadmap rather than importance. The direction is toward treating merged as better, when the socket leak took 27 days and the multimodal crash never landed in the form offered.

**The #1808 line-count artefact.** One request adds 682 lines by re-adding a file as new on its branch. The direction, if reported raw, is toward overstating the size of the unmerged work: the raw total of 773 additions is 8.5 times the artefact-free total of 91.

**Author-position bias.** The author is the contributor, the analyst, and the subject. The direction is toward overstating the importance of his own fixes, and toward framing the framework's gaps as the paper's headline.

**No outcome data.** No federation run, no hospital deployment, and no user was studied. The paper shows what the code needed, not what happened when the code ran in a hospital.

**No patient data, and the privacy claim stays narrow.** This paper studies public software records. It does not test whether federated learning protects patient privacy in practice.

**No patient or clinic-operator voice.** No patient or clinic operator was spoken to, and no patient, clinic, or population information exists in the dataset. The direction is toward a paper about small clinics and their patients that never hears from either.

**Unknown deployment context for #1804.** The record does not state who runs `configure_peer.py`, in which step, or how often. The direction is toward overstating a setup-time script as a runtime failure mode.

**Current-code check limits.** The #1800 re-check read code only and ran nothing, so it does not settle whether the fault persists end to end (Appendix C).

## 5. Conclusions

Federated learning works. The literature shows it across 10 institutions on brain tumour segmentation and 20 institutes on COVID-19 outcomes [4][5], with models that match centralised training while the raw records stay where they started by design, though the model updates that leave the site can in principle reveal information about training data [2]. In the maintenance record of one framework, read in June 2026, the fixes were small and concrete. Eight pull requests, 6 distinct fixes, 3 merged. Three of the 6 concern handles or sockets, 2 concern error text, and 1 concerns a data-format crash. The merged work totals 25 additions and 34 deletions across 9 file changes (8 distinct files, including 2 test files), and only one merged fix changes runtime behaviour. In the June 2026 code, a socket went unclosed on a failed connection attempt in a retry loop. Error messages printed enum names instead of codes, or raised a new error that hid the real one. A dataset with an ECG and a CT in the same record was rejected at initialisation with a named error code. None of these is a failure of the learning algorithm. All of them are failures of the code that has to keep a node alive.

### 5.1 Future work

Three follow-ups are set out below, in this order, and each is specified so a reader can tell whether it could be joined. The first is a check on the unmerged fixes, and it is the only one specified tightly enough to run as written: re-open the multimodal crash (#1800) and the masked error (#1804) against the current codebase, test whether the underlying faults still exist by running the repro rather than reading the code, and record the maintainer's decision with reasons, so the next contributor does not repeat work that was already done. Tables 5 and 6 (Appendix D) specify the longevity and small-site deployment study designs. The hypothesis from this paper is that most interventions will be plumbing, and the study should be designed to prove that hypothesis wrong if it can.

### 5.2 Implications

A single outside contributor, reading one framework closely over 11 days, found 6 distinct faults, 3 of which the maintainers merged. That is a usable pattern for anyone building clinical AI on open-source frameworks, and the audience for it is researchers and service teams who can read code, not a one-operator practice: a non-developer operator cannot do the code review this section recommends. Read the transport and process code before you read the model code, because that is where the failures that end a deployment live. That advice comes from one contributor's single reading session, with no denominator of framework failures and no baseline rate, so it is a place to start looking, not a finding about where federated-learning failures live in general. Table 7 (Appendix D) states what is known and what is not, so the advice is not mistaken for a priced plan.

The privacy architecture is only as good as the node that keeps it running, in the architectural sense: keeping a node alive is what lets the federation work at all. It does not purchase privacy. A node with every socket closed and every handle freed would still send model updates that can in principle reveal information about training data, and that vector was not tested here. Treat an unreadable error message as a possible participation barrier for small sites, and test whether it is one, rather than assuming it.

## Declarations

**Funding.** None. This work received no grant or sponsor support.

**Conflicts of interest.** The author declares no conflicts of interest and no industry affiliations of any kind. The author is an independent researcher. The eight pull requests analysed here are the author's own: he is the contributor whose work is being evaluated, the coder of his own fixes, and the subject of the analysis, and that interest is disclosed here as well as in Sections 2.2 and 4.5.

**Data availability.** Every pull request analysed here is public at github.com/fedbiomed/fedbiomed. The dataset extracted on 18 November 2026 (week6_pr_dataset.csv, dataset version 2, plus the raw API JSON snapshots) is available with this manuscript, version-stamped and SHA-256 checksummed. Version 1 was deposited on Zenodo (DOI 10.5281/zenodo.25577512); version 3 has no persistent identifier yet.

**Ethics.** This study is not human-subjects research. It used public software records only and involved no patient data. It makes no clinical recommendation to any individual reader.

**AI assistance.** Drafting and editing support came from Muse, an AI assistant, and the pull-request code was developed with AI assistance, as disclosed in the pull request bodies. The author reviewed the full text, verified the counts against the GitHub API extraction of 18 November 2026, and takes full responsibility for the content.

**Pre-submission peer review.** The draft received structured multi-agent pre-submission peer review. The human author reviewed every comment and is accountable for the final text.

**Licences.** The manuscript and the dataset are released under a Creative Commons Attribution 4.0 International (CC BY 4.0) licence. The licence covers the author's extraction and tabulation, not the underlying Fed-BioMed code or GitHub content, which remain under their own licences.

**Author contributions.** The author designed the study, extracted and coded the data, and wrote the paper.

**Version history.** Version 3, 30 December 2026, condensed the main text and moved per-fix detail, the codebook table, extraction inventory, and future-work design tables to appendices after the References; no findings were changed.

## References

1. Rieke N, Hancox J, Li W, Milletari F, Roth HR, Albarqouni S, et al. The future of digital health with federated learning. NPJ Digit Med. 2020;3:119. doi:10.1038/s41746-020-00323-1.
2. Kaissis GA, Makowski MR, Ruckert D, Braren RF. Secure, privacy-preserving and federated machine learning in medical imaging. Nat Mach Intell. 2020;2(6):305-311. doi:10.1038/s42256-020-0186-1.
3. McMahan HB, Moore E, Ramage D, Hampson S, Aguera y Arcas B. Communication-efficient learning of deep networks from decentralized data. In: Proceedings of the 20th International Conference on Artificial Intelligence and Statistics (AISTATS); 2017. p. 1273-1282.
4. Sheller MJ, Edwards B, Reina GA, Martin J, Pati S, Kotrotsou A, et al. Federated learning in medicine: facilitating multi-institutional collaborations without sharing patient data. Sci Rep. 2020;10:12598. doi:10.1038/s41598-020-69250-1.
5. Dayan I, Roth HR, Zhong A, Harouni A, Gentili A, Abidin AZ, et al. Federated learning for predicting clinical outcomes in patients with COVID-19. Nat Med. 2021;27(10):1735-1743. doi:10.1038/s41591-021-01506-3.
6. Kairouz P, McMahan HB, Avent B, Bellet A, Bennis M, Bhagoji AN, et al. Advances and open problems in federated learning. Found Trends Mach Learn. 2021;14(1-2):1-210. doi:10.1561/2200000083.
7. Li T, Sahu AK, Talwalkar A, Smith V. Federated learning: challenges, methods, and future directions. IEEE Signal Process Mag. 2020;37(3):50-60. doi:10.1109/MSP.2020.2975749.
8. Crowson MG, Moukheiber D, Arevalo AR, Lam BD, Mantena S, Rana A, et al. A systematic review of federated learning applications for biomedical data. PLOS Digit Health. 2022;1(5):e0000033. doi:10.1371/journal.pdig.0000033.
9. du Terrail JO, Ayed SS, Cyffers E, Grimberg F, He C, Loeb R, et al. FLamby: datasets and benchmarks for cross-silo federated learning in realistic healthcare settings. In: Advances in Neural Information Processing Systems 35 (NeurIPS 2022), Datasets and Benchmarks Track; 2022. p. 5315-5334.
10. Warnat-Herresthal S, Schultze H, Shastry KL, Manamohan S, Mukherjee S, Garg V, et al. Swarm Learning for decentralized and confidential clinical machine learning. Nature. 2021;594(7862):265-270. doi:10.1038/s41586-021-03583-3.
11. Brisimi TS, Chen R, Mela T, Olshevsky A, Paschalidis IC, Shi W. Federated learning of predictive models from federated electronic health records. Int J Med Inform. 2018;112:59-67. doi:10.1016/j.ijmedinf.2018.01.007.
12. Cremonesi F, Vesin M, Cansiz S, Bouillard Y, Balelli I, Innocenti L, et al. Fed-BioMed: open, transparent and trusted federated learning for real-world healthcare applications. arXiv:2304.12012. 2023.
13. Silva S, Altmann A, Gutman B, Lorenzi M. Fed-BioMed: a general open-source frontend framework for federated learning in healthcare. In: Domain Adaptation and Representation Transfer, and Distributed and Collaborative Learning (MICCAI 2020 workshops). Lecture Notes in Computer Science, vol 12444. Cham: Springer; 2020. p. 201-210. doi:10.1007/978-3-030-60548-3_20.
14. Grottke M, Trivedi KS. Fighting bugs: remove, retry, replicate, and rejuvenate. Computer. 2007;40(2):107-109. doi:10.1109/MC.2007.55.

## Appendix A. Extraction inventory and dataset columns

In a second pass on the same day, the record was completed with the endpoints the first pass had missed: issue comments (12 in total), review comments (1), reviews (5 in total), and timelines for all 8 requests, the linked issues #1799 and #1724, pull request #1741, and the releases and tags. The merged fixes were checked against releases v6.3.3 and v6.4.0 through the compare API, using the merge commits as the base. The snapshot is deposited with this paper as raw API JSON: search_fedbiomed.json, pr_fedbiomed_*.json, files_fedbiomed_*.json, repo_fedbiomed.json, comments_18xx.json, review_comments_1804.json, reviews_18xx.json, timeline_18xx.json, issue_1799.json, issue_1724.json, pr_1741.json, releases_fedbiomed.json, tags_fedbiomed.json, and compare_18xx_v6xx.json, with a matching .err file beside each fetch. The Gate 4 current-code check is deposited beside it: current__dataset.py, current__image_label_dataset.py, and current__custom_dataset.py, with the contents-API JSON beside them (current_dataset_py.json, current_image_label_dataset.json, current_custom_dataset.json, current_dataset_dir.json, current_native_dataset.json, and current_native_dataset_develop.json), each with its .err file beside it. The contents-API record for _native_dataset.py is a 404, recorded in current_native_dataset.err and current_native_dataset_develop.err, which is the evidence that the file no longer exists on the develop branch. All `.err` files are 0 bytes except `current_native_dataset.err` and `current_native_dataset_develop.err`, which record the 404. The flat dataset is week6_pr_dataset.csv (dataset version 2, 18 November 2026; SHA-256 checksum in extraction-summary.md). The deposited set also contains extraction-summary.md, which tabulates the same counts as this paper, and make_figures.py, which builds Figures 1 and 2 from the CSV. No comments, reviews, or timeline endpoint was left unfetched for these 8 requests.

The dataset columns are defined as follows. `pr_number` is the GitHub pull request number. `title` is the pull request title as written by the author, including its `Fixes #…` link. `state` is the API state at extraction, `closed` for all eight. `merged` is true when the API reports the request merged, with `merged_at` the merge timestamp. `created_at` and `closed_at` are full ISO 8601 timestamps in UTC, as returned by the API; the first version of this dataset truncated them to dates, and version 2 restores the full timestamps so sub-day intervals such as the 13-minute life of #1808 can be checked from the CSV. `additions`, `deletions`, and `changed_files` are the API line and file counts. `commits` is the commit count on the request. `files` lists the changed files, separated by semicolons. `html_url` is the public pull request page.

## Appendix B. Codebook assignment

**Table 3.** Codebook assignment: each distinct fix, its pull requests, its theme, and the file evidence. Secondary effects are noted, not counted twice.

| Fix | Pull requests | Theme | File evidence |
|---|---|---|---|
| A. Socket leak | #1806 | Resource leak | `fedbiomed/transport/client.py`, `is_server_alive()` closes the socket on the failure path |
| B. Log-handle leak | #1808, #1809, and the `node_pm.py` half of #1811 | Resource leak (one handle; accumulation unproven) | `fedbiomed/node/node_pm.py`, `start()` closes the log handle before re-raising |
| C. Enum error code | #1803 | Error-message legibility | `fedbiomed/transport/client.py`, `controller.py`, `server.py`, `.value` added to 11 f-strings |
| D. Masked file-open error | #1804 | Error masking | `envs/vpn/docker/vpnserver/build_files/vpn/bin/configure_peer.py`, `save_config_file()`; secondary: also closes a handle leak on the template-read path, counted once here |
| E. Redundant close and certificate message | #1811 (without its `node_pm.py` half), #1819 | Handle hygiene | `fedbiomed/common/certificate_manager.py`, `serializer.py`, `common/utils/_utils.py`, plus 2 test files in #1819; secondary: also fixes the misleading certificate error message, counted once here |
| F. Dict-of-tensors crash | #1800 | Data-format crash | `fedbiomed/common/dataset/_dataset.py`, `_image_label_dataset.py`, `_native_dataset.py` |

## Appendix C. Per-fix record detail not in Section 3.3

This appendix carries only what Section 3.3 does not: review history, closure reasons, verification limits, and the current-code check. The fix narratives themselves are in Section 3.3 and are not repeated here.

**Fix A (socket leak, #1806).** A researcher server that is down leaks one socket per call, not per retry in the loose sense, and the leaks accumulate while retries continue. One pre-existing behaviour the fix preserves: the loop over `getaddrinfo` results returns `False` on the first address failure without trying the remaining addresses. The fix was approved by leonard2103 ("LGTM", 16 July 12:30 UTC) and merged by leonard2103 the same day at 12:56 UTC.

**Fix B (log-handle leak, #1808/#1809).** Neither attempt was merged, and the log-handle fix was not carried into #1819, the merged resubmission, which dropped the `node_pm.py` half. The reason #1809 closed is in the record: the contributor closed it on 29 June, writing that upstream had refactored the `output_target` parameter, the fix no longer applied, and it was replaced by a new consolidated request. #1808 was closed by the contributor on 19 June in favour of a fresh request rebased on current master to resolve merge conflicts. Whether the fault still exists in the current code was not checked in this study. Fix B is grouped with the socket leak in the theme count only, not in the visibility count.

**Fix C (error-code fix, #1803).** No `ErrorNumbers` definition is in the deposited snapshots, so whether the f-string renders the enum name or its value cannot be checked from the materials; the before-and-after rendering is attributed to the pull request body. The rest of the codebase, including `secagg_manager.py` and `metrics.py`, already used `.value`. Eleven is the count of references changed, out of 12 `ErrorNumbers.FB628` references in f-strings across the transport module: one further reference already had `.value`. The pull request body's own Verification section says "Verified all 12", while its Problem section says 11 error messages; the manuscript follows the diff, which is 2 + 3 + 6 = 11 lines changed. The fix was approved by leonard2103 ("LGTM", 29 June 09:31 UTC) and merged by leonard2103 at 09:55 UTC, with no comments at all on the request.

**Fix D (masked error, #1804).** The fix moved the template and config reads to `with` context managers, but the output handle in `save_config_file()` is opened with `run_drop_priv(open, …)` and closed in a `try/finally`, not with a `with` block, because `run_drop_priv` is not a context manager. The fix also closes a second leak the old code carried: the old code opened `f_config` before the template read, so a template-open failure leaked the already-opened output handle too, and the fix reorders the open to after the template read. The record does not state who runs the script, in which step, or how often, and it does not show that a clinic operator ever runs it, so the operational claim for this fix stays small: a masked error in a setup-time script. The fix was closed unmerged by leonard2103 on 14 September with no closing comment. The contributor fixed it to `try/finally` on 29 June and 1 July and asked for re-review; srcansiz replied on 2 July that the VPN-layer part needed a complete setup test to check for regressions, that the images would have to be rebuilt, and that it might take some time. No further maintainer reply is in the record, and the 87 days may reflect testing capacity for a peripheral file, not review neglect. Whether the fault still exists in the current code was not checked in this study.

**Fix E (redundant close, #1811/#1819).** Two of the five files changed by #1819 are tests: `tests/test_certificate_manager.py` (+0/-4) and `tests/test_common_utils.py` (+0/-1). The +1/-11 breaks down as the certificate message change (+1/-1), five `close()` removals in production code (-5), and five test-line deletions (-5). leonard2103 commented on 30 June that the changes were right and necessary but the tests were not up to date and needed updating too. The contributor updated the tests the same day, removing close assertions in test_08 and test_10 and a redundant `file.close()` in test_03. leonard2103 approved ("LGTM. I will rebase and merge.", 1 July 08:13 UTC) and merged at 09:40 UTC.

**Fix F (multimodal crash, #1800): closure and current-code check.** The fix touched 3 files in the dataset layer (`_dataset.py`, `_image_label_dataset.py`, `_native_dataset.py`), 31 additions and 8 deletions, and targeted the paths `NativeDataset`, `_ImageLabelDataset`, and `_default_types_torch`; pull request #1741, which fixed `CustomDataset` only, predates #1800 by six weeks, and issue #1799, the author's own issue for #1800, was closed by leonard2103 the same day as #1800. Whether the other paths still crash was checked against the current code on 18 November 2026. The check found that `fedbiomed/common/dataset/_native_dataset.py` no longer exists on the `develop` branch: the contents API returned 404, and a directory listing of `fedbiomed/common/dataset/` confirms the file is gone, so the module was restructured after June. In the two surviving files, no dict handling exists. In current `_dataset.py`, `_default_types_torch` still takes a `torch.Tensor`, raises `FB632` for anything else, and `_validate_format_conversion` still requires the converted data to be a `torch.Tensor`, so a dict would still fail at that check. In current `_image_label_dataset.py`, the TORCH converter still calls `torch.tensor(x)` for non-image input, which fails on a dict. By contrast, current `_custom_dataset.py` does handle dict-of-tensors input, which is the path #1741 fixed. What the check could not settle: where the old `_native_dataset.py` converter went, whether some other path now accepts dicts, and whether the crash reproduces on a run, because no code was executed and no test suite was run. The fault as #1800 described it still appears present in the two surviving files checked, but that is a code-reading result, not a run result, and the paper does not use #1800 as evidence of a live data fault. Two further limits apply to the fix itself. The deposited verification never executed the patched code: it defines a hand-written lambda re-implementing the converter and asserts on that, without importing or calling the patched `_native_to_framework`, `_default_types_torch`, or `DataManager`, and it tests a CT shape of (1, 64, 64) against the repro's (1, 64, 64, 64). And the dict fix is one level deep: only `_default_types_torch` in `_dataset.py` recurses into dict values, so a dict-of-dicts value would still reach `torch.tensor(dict)`. No test-suite run is in the record for any of the eight fixes. The original report, issue #1724, was a real user dataset, but the repro in #1800 is synthetic (`torch.randn` tensors), so "the kind a real hospital produces" is asserted, not shown, and the paper drops that phrasing.

## Appendix D. Future-work designs and deployment burden

Section 5.1 sets out the follow-ups; this appendix carries the two design outlines behind it, a longevity study (Table 5) and a small-site deployment study (Table 6), plus the deployment-burden summary (Table 7). Both are design outlines, not joinable protocols: the support contact and any operator-time rate must be fixed in the protocol before recruitment.

**Table 5.** Longevity study design. A bench test with no patient data.

| Element | Design |
|---|---|
| Setting | Laboratory bench, not a live clinic. One Fed-BioMed node against a researcher server. |
| Version and commit | Fed-BioMed v6.5.0 (6 November 2026), or the `develop` tip at the study start, recorded by commit hash. Baseline: the same node with the three merged fixes reverted, so the leak rate with and without the fixes is measured. |
| n | At least 3 nodes, one per outage schedule, so a single machine fault cannot stand in for a result. |
| Duration | 14 days per node. |
| Outage schedule | Researcher server down on a schedule: 30 minutes down every 6 hours, plus one 8-hour overnight outage. |
| Primary metric | Open file descriptors and open handles on the node process, sampled every 60 seconds, plus the retry interval of `_call_researcher()`, recorded from the code and from the log. |
| Success criterion | The fixed node holds a flat descriptor count across all outages; the baseline node climbs by one descriptor per failed call. |
| Operator time and cost | Bench time only: setup estimated at one working day for a developer, monitoring automated. No clinic operator time. |
| Support and rollback | No live practice is involved. If the node dies, restart it and log the restart as data. |
| Governance basis | None needed: no patient data, no clinical records, synthetic data only. |

::: {.keep-together}
**Table 6.** Small-site deployment study design. A real clinical setting, so governance comes first.

| Element | Design |
|---|---|
| Setting | One small practice with one operator and no site reliability team, plus a matched research-lab site as a comparator. |
| Version and commit | Fed-BioMed v6.5.0 or later, recorded by commit hash, installed from a release, not built from main. |
| n | 2 sites in the pilot: 1 small practice, 1 research lab. A larger n needs a protocol, not a pilot. |
| Duration | 12 weeks, including 2 weeks of install and training before any federation runs. |
| Intervention log | Every failure that needs a human to intervene is logged with time, symptom, the step taken, time to resolve, and whether it was plumbing or learning. |
| Primary metric | Interventions per week per site, split by plumbing versus learning, and operator minutes per week. |
| Success criterion | The study can say, with a log rather than an impression, whether most interventions are plumbing, and how many operator minutes a week the node costs. |
| Operator time and cost | Planning assumption only, not measured: the operator spends 2 hours a week on the node, plus a one-off 8 hours for install and training. The protocol must set the real rate and pay for the time before recruitment. |
| Support and rollback | A support contact named in the protocol before recruitment, with a response commitment: an answer within 4 working hours on a weekday (9 am to 5 pm, Monday to Friday). A written restart procedure is kept at the practice. Friday and out-of-hours procedure: if the node breaks after 4 pm on a Friday, or at any other time outside working hours, the operator stops the node, logs the failure with the time and the symptom, and emails the support contact; the practice stays out of the federation until the next working day, when the support contact answers within 4 working hours. Rollback: if the node dies mid-study, the practice stops participating until the node is restored, and no patient care is affected, because the node is research participation, not a clinical system. |
| Governance basis | Required before any real clinical data is touched: ethics review, a data-protection assessment, and a data-sharing and governance basis for the model updates that leave the building. Patients must be told their clinic has joined a federation, and told whether they can opt out, who governs the updates, and what the clinic will tell them when its node drops out. |
| Patient and operator voice | The study speaks to small-site operators and patients about what dropout, consent, and notification would actually mean to them, and reports what they said. |
:::

**Table 7.** Deployment prerequisites and operating burden. "Not measured" means this study did not measure it, not that it is zero.

| Step | What it needs | Skill assumed | Measured here |
|---|---|---|---|
| Install | A server or virtual machine, an operating system, a Python environment, network access, and certificates, all implied by the code paths in this paper | Can install Python packages and follow a setup guide | Not measured: no install time recorded |
| VPN and certificate setup | The VPN server image and peer configuration (`configure_peer.py`), and certificate files | Can run a Docker build and handle certificate files | Not measured |
| Monitoring | A way to watch the node and read its log, and a descriptor count if a leak is suspected | Can read a Python traceback and run a restart | Not measured: no monitoring minutes recorded |
| Restart and upgrade | A restart procedure and a release to install from, v6.4.0 or later for the three merged fixes | Can restart a service and install a release | Not measured: whether a restart is safe, quick, or state-preserving is unknown |
| Cover when the operator is away | A named second person or a support contact | None assumed | Not measured |

