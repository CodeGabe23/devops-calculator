# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: 9b3736c8ca18cf8a786b1d2fab0108639d12e3a4
- Reused lab files, tests and examples: calculator.py, batch_runner.py, batch_calculator.py, data/
- Feature branch and PR: coursework, https://github.com/CodeGabe23/devops-calculator/tree/coursework, evidence/
- Self-review: batch_runner.py stayed the same, process_calculation() function trimmed whitespace and check errors in order.

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: process_calculation(), adn error handling in test_batch_calculator.py
- Expected result and actual failure: calling the func raised NotImplementedError no matter what.
- Before/fix commits: e57ef4cffea1720073c941a5849e121aad6adc92
- Failing/passing local runs: evidence/local-before.txt, evidence/local-after.txt
- Failing/passing CI runs: evidence/ci-before.txt
- CI diagnosis: Triggered on push / pull request on a GitHub hosted runner in the check workflow job during the pytest step, failing with NotImplementedError
- Cause and implementation fix: process_calculation in batch_calculator.py was left as an unimplemented placeholder, so they were implemented.

## 3. Repeatable checks and local hook

- Common check script: check.sh, ran locally as ./check.sh
- Prerequisites and hook installation: Requires Python 3 with pytest installed and an executable hook at .git/hooks/pre-commit
- Blocked commit attempt: [short transcript, base commit and working-tree state]
- Permitted commit after the fix: [short transcript and resulting hash]
- Hook limitations and independent CI checks: Local pre commit hooks only exist inside a local .git/hooks/ directory (so they must be copied in teh fresh clone)

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: python3 batch_runner.py data/normal.csv evidence/normal-output.csv > evidence/normal-stdout.txt 2> evidence/normal-stderr.txt
- Container build/run commands and image tag: Built using Dockerfile .dockerignore
- Input/output transfer: Input CSVs are either included in the build context or mounted into the container at runtime
- Mixed-run interpretation: batch_runner.py processes all rows in mixed.csv, writes row,status,result,error_code to the output CSV
- Python version and Docker environment: 3.14, Docker version 29.10.1, build c48360f

## 5. Container checks in CI during development

- Checked-out source commit and CI run: evidence/comparator-check.txt, evidence/smoke-output.csv
- Test gate, image build and smoke-test outcomes: The workflow runs unit tests first as a quality gate, then builds the Docker image from Dockerfile, and finally runs the container smoke test scripts/smoke.sh, scripts/compare_csv.py
- Smoke fixture and expected-output check: Runs the containerized batch runner against data/smoke.csv and compares the generated output CSV against data/smoke-expected.csv using scripts/compare_csv.py
- Failure handling: If pytest fails, the test gate exits non zero and stops the pipeline before building or running the container if the container exits non zero or compare_csv.py detects a difference from data/smoke-expected.csv

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: Followed README.md to install dependencies, run ./check.sh / python3 -m pytest, copy hooks/pre-commit into .git/hooks/pre commit, run native batch commands, and build the Docker image and smoke check
- Outcome and any limitations: Commands succeeded in a clean checkout once hooks/pre-commit was copied into .git/hooks/pre-commit and made executable

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
