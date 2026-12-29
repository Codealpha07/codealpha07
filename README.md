<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/header-dark.svg">
  <img src="./assets/header-light.svg" width="100%" alt="Devu Gupta. Backend and systems engineer, IIIT Gwalior, class of 2028. Focus: storage engines, compilers and ML runtimes. Software engineering intern at KoinX. Contributing to CERN SOFIE and clad. Open to SDE and backend internships.">
</picture>

[LinkedIn](https://www.linkedin.com/in/devugupta/) &nbsp;&middot;&nbsp; [Email](mailto:guptadevu321@gmail.com) &nbsp;&middot;&nbsp; [LeetCode](https://leetcode.com/u/codealpha07/) &nbsp;&middot;&nbsp; [Codeforces](https://codeforces.com/profile/CodeAlpha07)

I'm an Integrated B.Tech + M.Tech (IT) student at IIIT Gwalior. I like working below the interface: storage engines, compilers and ML runtimes, and the pipelines that move data reliably. I'm currently a Software Engineering Intern at KoinX and contribute to CERN's SOFIE inference engine and the clad automatic-differentiation compiler plugin.

**Open to SDE, backend and ML engineering internships.**

## Experience

**Software Engineering Intern, [KoinX](https://koinx.com/)** &nbsp;|&nbsp; crypto tax platform, 1.5M+ users &nbsp;|&nbsp; Feb 2026 – present
- Built **[KoinX Connect](https://chromewebstore.google.com/detail/koinx-connect/pkjldololedegkmjjinfdcibijhneaae)**, a Manifest V3 Chrome extension that pulls transaction reports from 9+ exchanges in one click. It supports the main data-ingestion pipeline.
- Designed a registry-driven engine for the asynchronous export flows, cutting an average report export from about 10 minutes to under 45 seconds.
- Automated multi-year exports with per-exchange pagination, CSV sanitization, Gmail API report retrieval and direct uploads to S3.

**Backend Developer Intern, AMR Group** &nbsp;|&nbsp; May – Jul 2024
- Built EcoTracker, a carbon-emissions tracker used by 500+ people (Node.js, Express, MongoDB, JWT auth).

## Open source

I contribute to C++ scientific-computing projects. These are the changes I'm proudest of:

| Project | What was wrong | What I changed | Pull request |
|---|---|---|---|
| **clad** (C++ automatic differentiation) | Stepping a `std::vector` iterator with `++` inside a differentiated function gave wrong gradients or aborted with `double free or corruption` ([#2694](https://github.com/vgvassilev/clad/issues/2694)). | Fixed three faults in the `++` reverse-mode rules, added rules for `--`, and limited them to bidirectional iterators. Added tests, six of which fail on master. | [#2697](https://github.com/vgvassilev/clad/pull/2697) <br><sub><!-- status:vgvassilev/clad#2697 -->Open<!-- /status --></sub> |
| **SOFIE** (CERN ROOT's ONNX inference engine) | Generated CPU code for the ONNX `GRU` operator gave wrong results: an aliased SGEMM buffer, stale state between directions, and the wrong initial state for the reverse direction. | Fixed all three. Correct results across 96 GRU configurations went from **34/96 to 96/96**. Added 5 regression tests. | [#106](https://github.com/ML4EP/SOFIE/pull/106) <br><sub><!-- status:ML4EP/SOFIE#106 -->Open<!-- /status --></sub> |
| **SOFIE** | PyTorch exports of `AdaptiveMaxPool(1)` with dynamic shapes produce `GlobalMaxPool`, which SOFIE could not parse ([root#10360](https://github.com/root-project/root/issues/10360)). | Added the operator by reusing the existing pooling path, with 1-D/2-D/3-D CPU tests and an Alpaka GPU test. Outputs match PyTorch within 1.2e-7. | [#102](https://github.com/ML4EP/SOFIE/pull/102) <br><sub><!-- status:ML4EP/SOFIE#102 -->Open<!-- /status --></sub> |

<details>
<summary>All upstream pull requests</summary>

<!-- OSS:START -->
<!-- Updated daily by .github/workflows/open-source.yml. Do not edit by hand. -->
3 pull requests to 2 projects.

| Project | Pull request | Status | Date |
|---|---|---|---|
| clad | [#2697](https://github.com/vgvassilev/clad/pull/2697) Step the adjoint iterator back when reversing ++ and --. | Open | 2026-12-27 |
| SOFIE (CERN) | [#106](https://github.com/ML4EP/SOFIE/pull/106) fix: correct wrong results in generated CPU GRU code | Open | 2026-12-15 |
| SOFIE (CERN) | [#102](https://github.com/ML4EP/SOFIE/pull/102) feat: support the ONNX GlobalMaxPool operator | Open | 2026-12-11 |
<!-- OSS:END -->

</details>

## Projects

**[AlphaDB](https://github.com/Codealpha07/AlphaDB--Key-Value-Store)** &nbsp; [![CI](https://github.com/Codealpha07/AlphaDB--Key-Value-Store/actions/workflows/ci.yml/badge.svg)](https://github.com/Codealpha07/AlphaDB--Key-Value-Store/actions/workflows/ci.yml)<br>
<sub>C++17, CMake, POSIX sockets, multithreading</sub><br>
A Bitcask-style persistent key-value store: append-only log, in-memory hash index, CRC32-checked records with torn-write recovery, and a multi-threaded TCP server. CI runs the tests on Linux and Windows and under AddressSanitizer and UBSan. The README lists the known limitations and what I'm fixing next.

**[GitLore](https://github.com/Codealpha07/GitLore)** &nbsp;|&nbsp; [Live](https://gitlore-weld.vercel.app/) &nbsp;|&nbsp; HackByte 4.0 finalist<br>
<sub>TypeScript, Hono, React, MongoDB Atlas Vector Search, Gemini</sub><br>
Turns a repository's merged pull requests into a searchable record of engineering decisions, with cited chat answers. Team project; I built the review-comment explainer (schema-validated issue, fix and confidence from the diff and its surrounding code) and its integration into the ingestion pipeline.

**[Drone Traffic Tracker](https://github.com/Codealpha07/Neuro-Adaptive-Multi-Object-Tracker-NAMOT-for-Drone-Based-Traffic-Analytics)**<br>
<sub>Python, PyTorch, RT-DETR, DINO, SAHI</sub><br>
Detects and tracks every road user in drone footage of crowded Indian intersections, then flags unsafe events. Team project; I built the detection stage (SAHI tiling with RT-DETR/DINO) and the multi-layer tracker. On a dense test video with 47,000 hand-labelled boxes, it reaches **73.3% IDF1** and **85.5% precision**.

**[IntelliDoc](https://github.com/Codealpha07/IntelliDoc)** &nbsp;|&nbsp; Adobe India Hackathon<br>
<sub>Python, PyMuPDF, Tesseract OCR, Docker</sub><br>
Extracts document structure from PDFs in 6 languages, with OCR for scanned pages, and ranks the sections most relevant to a reader's role and task. 94% top-section precision, checked by hand across 10 personas and 60+ documents.

**[CivicSense](https://github.com/Codealpha07/civicsense)**<br>
<sub>Node.js, Express, MongoDB, JavaScript, Twilio</sub><br>
A platform where citizens report local issues and municipal staff track them to resolution. Team project; I wrote most of the commits, including the admin portal, SMS one-time-password sign-in, the citizen dashboard, the mobile layout and the production deployment fixes.

**[AudiBliz](https://github.com/Codealpha07/AudiBliz)** &nbsp;|&nbsp; 6th place, Murf AI Coding Hackathon<br>
<sub>JavaScript, Chrome Extension API, Murf API</sub><br>
A Chrome extension that reads any web article aloud in the listener's chosen language.

## Achievements

- **LeetCode** Guardian (2141) &nbsp;|&nbsp; **Codeforces** Specialist (1595), peak Expert (1682) &nbsp;|&nbsp; **CodeChef** 4★ (1884)
- National Semi-Finalist, Google's The Big Code Challenge 2026
- National Semi-Finalist, Flipkart GRiD 7.0 (160,000+ participants)
- 6th place, National Murf AI Coding Hackathon
- Solving LeetCode's problem of the day: [LeetCode-POTD](https://github.com/Codealpha07/LeetCode-POTD)

## Tools

**Languages:** C++, Python, TypeScript, JavaScript, C<br>
**Backend:** Node.js, Express, Hono, FastAPI, MongoDB<br>
**Systems:** CMake, POSIX sockets, multithreading, Docker, Linux, GitHub Actions<br>
**ML:** PyTorch, ONNX, RAG with vector search, Gemini API

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Codealpha07/Codealpha07/output/github-contribution-grid-snake-dark.svg">
  <img src="https://raw.githubusercontent.com/Codealpha07/Codealpha07/output/github-contribution-grid-snake.svg" width="100%" alt="Animation of a snake eating Devu Gupta's GitHub contribution graph">
</picture>
