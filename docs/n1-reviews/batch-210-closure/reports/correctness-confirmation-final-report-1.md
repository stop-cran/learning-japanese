B210 final confirmation (correctness + scoped coverage)

Snapshot: 6069b8c188750c489b7bec8af4f23fe496ca6add; contentVersion 2e8745c882b1be2a; manifest SHA-256 507545eb…1880 (as stated, not recomputed by me).

Scope: Correctness and Scoped coverage only. Fresh reads, final packet: file list, revision-from-expanded.diff (full), word-article.txt (full 押印). Not read: snapshot.txt, inventory, gates, bindings, render locations, signatures. No Git access, no source fetches, no pixel or render check. Model: Claude Opus 5.5 (claude-opus-5.5).

Verdicts:
- words/押印.md: CLEAN, freshly read. The only learner change is line 35, "do not teach" → "do not assume". The new wording is a more accurate caution for the learner: the Daijisen example 署名して押印する includes signing, so assuming 押印 excludes a signature would be wrong. The rest of the body is unchanged from my 8e681945 reading. The JMdict 1180480 and Daijisen grounding, examples, reading split and quiz text are carried.
- The other 20 scopes: CLEAN for correctness and scoped coverage, carried from my 8e681945 review on your statement that their front matter and bodies are unchanged. The diff I read touches only manifest.json (contentVersion and the 押印 hash) and words/押印.md, which supports that.

Findings: none.

Optional (carried, unchanged):
- 押印 could note that it replaced 捺印 after postwar kanji and legal-wording reforms.
- 捺印 is an untagged quiz-collision-repair support word.
- The earlier carried notes still apply.
- 於 stays CLEAN only under the bounded B156 interpretation applied to the whole spelling.

Limits:
- Did not verify the LF preservation, normalization commit or signatures.
- Native witnesses and the 526 tests are carried, not checked by me.
- Unpublished; no publication claim.