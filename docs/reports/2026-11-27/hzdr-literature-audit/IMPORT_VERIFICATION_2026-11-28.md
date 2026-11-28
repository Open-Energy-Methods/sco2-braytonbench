# Import verification — 28 November 2026

Three original authored ZIP packages passed ZIP integrity tests and all 22 internal file SHA-256 comparisons (8 + 8 + 6, including repeated files). Each imported binary or text file was matched to the Git blob SHA computed locally from the exact original packaged bytes. Historical versions are intentionally preserved.

Reran the three verification scripts in temporary extracted directories. All exited successfully and reproduced the archived numerical ledgers byte-for-byte: Set 12 59, Set 13 130, Set 14 293. Note that verify_set12.py writes numerical_checks.csv, corresponding to numerical_checks_set12.csv in the combined package. SciPy is needed for Set 12. No new simulation or experiment was performed. The ledger discrepancy rows are not necessarily distinct source errors.

One standalone Audit_Set14.pdf in the working folder differed from the manifest (31,272 bytes versus 6,304 bytes in the original ZIP). The uploaded PDF is the original packaged version with matching SHA-256 53f163aad6acb03c02d4eda6efa8da984d642c1d9aaff4c2d5acde6d1b56898c. The standalone variant is not included. All three original documentation ZIPs and expanded copies are retained.

Original source-paper files and page images are not included; render manifests refer to the private source/page archive, not paths expected to resolve inside this public repository. Historical original audit sets 1–11 remain as previously imported extracts, not a complete binary archive. This commit changes documentation only and leaves simulation/release gates unchanged.
