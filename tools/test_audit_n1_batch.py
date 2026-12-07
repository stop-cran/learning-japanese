from pathlib import Path
import tempfile
import unittest
import xml.etree.ElementTree as ET

import yaml

from audit_n1_batch import (lexical_pair, metadata, reused_changes, runtime_delta,
                            support_mapping_rows, support_spelling)


class N1BatchRuntimeDeltaTest(unittest.TestCase):
    def setUp(self):
        self.before = {"contentVersion": "old", "files": {"words/a.md": "a"},
                       "images": {"images/a.webp": "b"}}
        self.after = {"contentVersion": "new",
                      "files": {"words/a.md": "c", "kanji/x.md": "d"},
                      "images": {"images/a.webp": "b"}}

    def test_exact_additions_and_recorded_reused_change(self):
        runtime_delta(self.before, self.after, {"kanji/x.md"}, {"words/a.md"})

    def test_rejects_unaccounted_addition(self):
        with self.assertRaisesRegex(ValueError, "additions differ"):
            runtime_delta(self.before, self.after, set(), {"words/a.md"})

    def test_rejects_removed_baseline(self):
        self.after["images"].clear()
        with self.assertRaisesRegex(ValueError, "removed"):
            runtime_delta(self.before, self.after, {"kanji/x.md"}, {"words/a.md"})

    def test_rejects_unrecorded_baseline_change(self):
        with self.assertRaisesRegex(ValueError, "Changed baseline"):
            runtime_delta(self.before, self.after, {"kanji/x.md"}, set())

    def test_cannot_allow_image_changes_as_reused_word_passage(self):
        self.after["images"]["images/a.webp"] = "changed"
        with self.assertRaisesRegex(ValueError, "Changed baseline"):
            runtime_delta(self.before, self.after, {"kanji/x.md"},
                          {"words/a.md", "images/a.webp"})

    def test_rejects_missing_recorded_change(self):
        self.after["files"]["words/a.md"] = "a"
        with self.assertRaisesRegex(ValueError, "Changed baseline"):
            runtime_delta(self.before, self.after, {"kanji/x.md"}, {"words/a.md"})


class N1BatchReusedChangesTest(unittest.TestCase):
    def setUp(self):
        self.old = "---\nword: A\nreading: a\nquiz_exclusions: [B]\n---\nA is a noun.\n"
        self.rows = [{"before": "A is a noun.", "after": "[A](../kanji/A.md) is a noun."}]
        self.new = self.old.replace("A is a noun.", self.rows[0]["after"])

    def test_accepts_legacy_link_only_edit(self):
        reused_changes(self.old, self.new, self.rows)

    def test_accepts_crlf_baseline_with_lf_recorded_insertion(self):
        rows = [{"before": "A is a noun.\n", "after": "A is a noun.\nA linked example.\n"}]
        new = self.old.replace(rows[0]["before"], rows[0]["after"])
        reused_changes(self.old.replace("\n", "\r\n"), new, rows)

    def test_accepts_crlf_current_text(self):
        reused_changes(self.old, self.new.replace("\n", "\r\n"), self.rows)

    def test_crlf_does_not_hide_unrecorded_prose(self):
        with self.assertRaisesRegex(ValueError, "exact edits"):
            reused_changes(self.old.replace("\n", "\r\n"),
                           self.new + "Extra prose.\n", self.rows)

    def test_crlf_does_not_allow_metadata_change(self):
        rows = [{"before": "reading: a\n", "after": "reading: b\n"}]
        with self.assertRaisesRegex(ValueError, "metadata changed"):
            reused_changes(self.old.replace("\n", "\r\n"),
                           self.old.replace("reading: a", "reading: b"), rows)

    def test_accepts_multiple_exact_edits_and_additive_exclusions(self):
        self.rows.append({"before": "quiz_exclusions: [B]", "after": "quiz_exclusions: [B, C]"})
        reused_changes(self.old, self.new.replace("[B]", "[B, C]"), self.rows, ["B", "C"])

    def test_accepts_first_recorded_exclusion(self):
        old = self.old.replace("quiz_exclusions: [B]\n", "")
        new = old.replace("reading: a\n", "reading: a\nquiz_exclusions: [C]\n")
        reused_changes(old, new, [{"before": "reading: a\n",
                                  "after": "reading: a\nquiz_exclusions: [C]\n"}], ["C"])

    def test_rejects_unrecorded_metadata_change(self):
        rows = [{"before": "reading: a", "after": "reading: b"}]
        with self.assertRaisesRegex(ValueError, "metadata changed"):
            reused_changes(self.old, self.old.replace("reading: a", "reading: b"), rows)

    def test_rejects_removed_original_exclusion(self):
        rows = [{"before": "[B]", "after": "[C]"}]
        with self.assertRaisesRegex(ValueError, "additive safeguards"):
            reused_changes(self.old, self.old.replace("[B]", "[C]"), rows, ["C"])

    def test_rejects_duplicate_exclusion(self):
        with self.assertRaisesRegex(ValueError, "additive safeguards"):
            reused_changes(self.old, self.new, self.rows, ["B", "B"])

    def test_rejects_unrecorded_prose(self):
        with self.assertRaisesRegex(ValueError, "exact edits"):
            reused_changes(self.old, self.new + "Extra prose.\n", self.rows)

    def test_rejects_ambiguous_replacement(self):
        with self.assertRaisesRegex(ValueError, "exactly once"):
            reused_changes(self.old + "A is a noun.\n", self.new, self.rows)

    def typing_hint_edit(self, hint="Use the ordinary numeral kanji."):
        row = {
            "before": "reading: a\n",
            "after": f"reading: a\ntyping_hint: {hint}\n",
            "typingHintChange": {
                "before": None, "after": hint,
                "reason": "The taught alternate spelling is not accepted by Type.",
            },
        }
        return self.old.replace(row["before"], row["after"]), row

    def test_accepts_exact_recorded_word_typing_hint(self):
        for hint in ("Use the ordinary numeral kanji.", "5", "Use X---Y.", "-", "?"):
            with self.subTest(hint=hint):
                new, row = self.typing_hint_edit(hint)
                try:
                    reused_changes(self.old, new, [row])
                except (ValueError, yaml.YAMLError) as error:
                    self.fail(f"A recorded word-only spelling cue must be accepted: {error}")

    def test_typing_hint_still_requires_a_separate_decision(self):
        new, row = self.typing_hint_edit()
        del row["typingHintChange"]
        with self.assertRaisesRegex(ValueError, "metadata changed"):
            reused_changes(self.old, new, [row])

    def test_coercion_equivalent_typing_hint_change_requires_a_decision(self):
        for previous, replacement in (("5", "05"), ("true", "yes")):
            with self.subTest(previous=previous, replacement=replacement):
                old, _ = self.typing_hint_edit(previous)
                row = {"before": f"typing_hint: {previous}\n",
                       "after": f"typing_hint: {replacement}\n"}
                new = old.replace(row["before"], row["after"])
                with self.assertRaisesRegex(ValueError, "metadata changed"):
                    reused_changes(old, new, [row])
                row["typingHintChange"] = {
                    "before": previous, "after": replacement,
                    "reason": "The displayed spelling cue changes.",
                }
                reused_changes(old, new, [row])

    def test_preserves_plain_typing_hint_during_body_only_edit(self):
        for hint in ("Use X---Y.", "-", "?"):
            with self.subTest(hint=hint):
                old, _ = self.typing_hint_edit(hint)
                new = old.replace(self.rows[0]["before"], self.rows[0]["after"])
                try:
                    reused_changes(old, new, self.rows)
                except (ValueError, yaml.YAMLError) as error:
                    self.fail(f"An unchanged valid plain spelling cue must be preserved: {error}")

    def test_batch_metadata_reader_preserves_accepted_raw_cues_and_later_fields(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            article = root / "words" / "A.md"
            article.parent.mkdir()
            for hint in ("5", "Use X---Y.", "-", "?"):
                with self.subTest(hint=hint):
                    text, _ = self.typing_hint_edit(hint)
                    article.write_text(text, encoding="utf-8")
                    try:
                        parsed = metadata(root, article.relative_to(root))
                    except (ValueError, yaml.YAMLError) as error:
                        self.fail(f"The batch must read an accepted spelling cue: {error}")
                    self.assertEqual(hint, parsed["typing_hint"])
                    self.assertEqual(["B"], parsed["quiz_exclusions"])

    def test_typing_hint_decision_must_bind_the_old_value_and_reason(self):
        for change in ({"before": "An absent old cue."}, {"reason": " "}):
            with self.subTest(change=change):
                new, row = self.typing_hint_edit()
                row["typingHintChange"].update(change)
                with self.assertRaises(ValueError):
                    reused_changes(self.old, new, [row])

    def test_recorded_typing_hint_must_satisfy_the_reader_limit(self):
        new, row = self.typing_hint_edit("Use the extraordinarily long spelling.")
        with self.assertRaises(ValueError):
            reused_changes(self.old, new, [row])

    def test_recorded_typing_hint_requires_one_plain_declaration(self):
        hint = "Use the ordinary numeral kanji."
        declaration = f"typing_hint: {hint}\n"
        for invalid in (f'typing_hint: "{hint}"\n', declaration * 2):
            with self.subTest(declaration=invalid):
                new, row = self.typing_hint_edit(hint)
                row["after"] = row["after"].replace(declaration, invalid)
                with self.assertRaises(ValueError):
                    reused_changes(self.old, new.replace(declaration, invalid), [row])

    def test_typing_hint_does_not_authorize_other_metadata_or_kanji_hints(self):
        new, row = self.typing_hint_edit()
        changed_reading = {"before": "reading: a\n", "after": "reading: b\n"}
        with self.assertRaisesRegex(ValueError, "metadata changed"):
            reused_changes(self.old, new.replace("reading: a\n", "reading: b\n"),
                           [row, changed_reading])
        with self.assertRaises(ValueError):
            reused_changes(self.old.replace("word: A\n", "kanji: A\n"),
                           new.replace("word: A\n", "kanji: A\n"), [row])

    def test_rejects_duplicate_typing_hint_decisions(self):
        new, row = self.typing_hint_edit()
        duplicate = {"before": "A is a noun.", "after": "A is a noun.",
                     "typingHintChange": dict(row["typingHintChange"])}
        with self.assertRaises(ValueError):
            reused_changes(self.old, new, [row, duplicate])

    def typing_alternatives_edit(self, previous=None, alternatives=None):
        alternatives = ["C"] if alternatives is None else alternatives
        old = self.old
        anchor = "reading: a\n"
        if previous is not None:
            anchor = "typing_alternatives: [" + ", ".join(previous) + "]\n"
            old = old.replace("reading: a\n", "reading: a\n" + anchor)
        declaration = "typing_alternatives: [" + ", ".join(alternatives) + "]\n"
        row = {
            "before": anchor,
            "after": ("reading: a\n" if previous is None else "") + declaration,
            "typingAlternativesChange": {
                "before": previous, "after": alternatives,
                "reason": "The source-backed Type clues overlap.",
            },
        }
        return old, old.replace(row["before"], row["after"]), row

    def test_accepts_recorded_additive_word_typing_alternatives(self):
        for previous, alternatives in ((None, ["C"]), ([], ["C"]), (["B"], ["B", "C"])):
            with self.subTest(previous=previous):
                old, new, row = self.typing_alternatives_edit(previous, alternatives)
                try:
                    reused_changes(old, new, [row])
                except ValueError as error:
                    self.fail(f"A separately recorded additive Type alternative must be accepted: {error}")

    def test_typing_alternatives_require_exact_separate_additive_decision(self):
        old, new, row = self.typing_alternatives_edit()
        unrecorded = {key: value for key, value in row.items() if key != "typingAlternativesChange"}
        with self.assertRaisesRegex(ValueError, "metadata changed"):
            reused_changes(old, new, [unrecorded])
        for change in ({"before": ["B"]}, {"after": ["B"]}, {"reason": " "}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                reused_changes(old, new, [{**row, "typingAlternativesChange": {
                    **row["typingAlternativesChange"], **change}}])
        for previous, alternatives in ((["B"], ["C"]), (["B", "C"], ["C", "B", "D"]),
                                       (None, []), (None, ["C", "C"]), (None, ["A"]),
                                       (None, ["../C"]), (["B"], ["B"])):
            with self.subTest(previous=previous, alternatives=alternatives), self.assertRaises(ValueError):
                old, new, row = self.typing_alternatives_edit(previous, alternatives)
                reused_changes(old, new, [row])

    def test_typing_alternatives_do_not_exempt_other_metadata_or_nonwords(self):
        old, new, row = self.typing_alternatives_edit()
        other = {"before": "reading: a\n", "after": "reading: b\n"}
        with self.assertRaisesRegex(ValueError, "metadata changed"):
            reused_changes(old, new.replace("reading: a\n", "reading: b\n"), [row, other])
        with self.assertRaises(ValueError):
            reused_changes(old.replace("word: A\n", "kanji: A\n"),
                           new.replace("word: A\n", "kanji: A\n"), [row])

    def test_typing_alternative_decision_binds_runtime_list_parsing(self):
        for raw, alternatives in (("[C,]", ["C"]), ("['C,D']", ["C,D"]),
                                  ('["\\u0043"]', ["C"]), ("[1e3]", ["1e3"]),
                                  ("[A'B]", ["A'B"])):
            with self.subTest(raw=raw):
                old, new, row = self.typing_alternatives_edit(alternatives=alternatives)
                plain = "typing_alternatives: [" + ", ".join(alternatives) + "]\n"
                invalid = f"typing_alternatives: {raw}\n"
                row["after"] = row["after"].replace(plain, invalid)
                with self.assertRaises(ValueError):
                    reused_changes(old, new.replace(plain, invalid), [row])

    def test_yaml_equivalent_alternative_rewrite_cannot_hide_bad_declarations(self):
        plain = "typing_alternatives: [C]\n"
        old = self.old.replace("reading: a\n", "reading: a\n" + plain)
        for invalid in ("typing_alternatives: [C,]\n", plain * 2,
                        plain + '"typing_alternative\\u0073": [C]\n'):
            with self.subTest(declaration=invalid), self.assertRaises(ValueError):
                reused_changes(old, old.replace(plain, invalid),
                               [{"before": plain, "after": invalid}])

    def test_typing_alternative_decision_checks_the_old_raw_list(self):
        old, new, row = self.typing_alternatives_edit(["C"], ["C", "D"])
        row["before"] = row["before"].replace("[C]", "[C,]")
        with self.assertRaises(ValueError):
            reused_changes(old.replace("[C]", "[C,]"), new, [row])
        for item, quoted in (("1e3", "'1e3'"), ("A'B", '"A\'B"')):
            with self.subTest(item=item):
                old, new, row = self.typing_alternatives_edit([item], [item, "C"])
                valid = f"[{quoted}, C]"
                row["after"] = row["after"].replace(f"[{item}, C]", valid)
                with self.assertRaises(ValueError):
                    reused_changes(old, new.replace(f"[{item}, C]", valid), [row])

    def test_equivalent_rewrite_cannot_remove_required_item_quoting(self):
        for item, quoted in (("1e3", "'1e3'"), ("A'B", '"A\'B"')):
            with self.subTest(item=item):
                declaration = f"typing_alternatives: [{quoted}]\n"
                unquoted = f"typing_alternatives: [{item}]\n"
                old = self.old.replace("reading: a\n", "reading: a\n" + declaration)
                with self.assertRaises(ValueError):
                    reused_changes(old, old.replace(declaration, unquoted),
                                   [{"before": declaration, "after": unquoted}])

    def test_accepts_native_quoted_strings_in_alternative_lists(self):
        for item, quoted in (("1e3", "'1e3'"), ("A'B", '"A\'B"')):
            with self.subTest(item=item):
                old, new, row = self.typing_alternatives_edit(alternatives=[item])
                row["after"] = row["after"].replace(f"[{item}]", f"[{quoted}]")
                new = new.replace(f"[{item}]", f"[{quoted}]")
                reused_changes(old, new, [row])
                reused_changes(new, new.replace("A is a noun.", "A is the model word."),
                               [{"before": "A is a noun.", "after": "A is the model word."}])

    def test_rejects_duplicate_or_shadowed_typing_alternative_records(self):
        old, new, row = self.typing_alternatives_edit()
        duplicate = {"before": "A is a noun.", "after": "A is a noun.",
                     "typingAlternativesChange": dict(row["typingAlternativesChange"])}
        with self.assertRaises(ValueError):
            reused_changes(old, new, [row, duplicate])
        declaration = "typing_alternatives: [C]\n"
        for invalid in (declaration * 2, "'typing_alternatives': [C]\n",
                        "typing_alternatives:\n  - C\n",
                        declaration + '"typing_alternative\\u0073": [C]\n'):
            with self.subTest(declaration=invalid), self.assertRaises(ValueError):
                reused_changes(old, new.replace(declaration, invalid),
                               [{**row, "after": row["after"].replace(declaration, invalid)}])


class N1BatchLexicalPairTest(unittest.TestCase):
    def setUp(self):
        self.entry = ET.fromstring("""<entry>
<k_ele><keb>A</keb></k_ele><k_ele><keb>B</keb></k_ele>
<r_ele><reb>a</reb><re_restr>A</re_restr></r_ele>
<r_ele><reb>b</reb></r_ele>
<r_ele><reb>katakana</reb><re_nokanji/></r_ele>
</entry>""")

    def test_accepts_exact_spelling_and_applicable_reading(self):
        self.assertTrue(lexical_pair(self.entry, "A", "a"))
        self.assertTrue(lexical_pair(self.entry, "A", "b"))
        self.assertTrue(lexical_pair(self.entry, "B", "b"))

    def test_rejects_restricted_reading_for_other_spelling(self):
        self.assertFalse(lexical_pair(self.entry, "B", "a"))

    def test_rejects_no_kanji_reading(self):
        self.assertFalse(lexical_pair(self.entry, "A", "katakana"))

    def test_rejects_absent_spelling_or_reading(self):
        self.assertFalse(lexical_pair(self.entry, "C", "b"))
        self.assertFalse(lexical_pair(self.entry, "A", "c"))


class N1BatchSupportSpellingTest(unittest.TestCase):
    def setUp(self):
        self.row = {"article": "words/または.md", "spelling": "又は"}
        self.meta = {"word": "または", "reading": "または", "kanji": []}
        self.text = "Hiragana is usual; 又は, written with [又](../kanji/又.md), is another spelling."

    def test_without_spelling_uses_headword(self):
        meta = {"word": "伯叔", "reading": "はくしゅく", "kanji": ["伯", "叔"]}
        self.assertEqual(support_spelling({"article": "words/伯叔.md"}, meta, "", "叔"), "伯叔")

    def test_accepts_kana_headed_article_with_taught_spelling(self):
        self.assertEqual(support_spelling(self.row, self.meta, self.text, "又"), "又は")

    def test_rejects_kanji_headed_article(self):
        meta = {"word": "又は", "reading": "または", "kanji": ["又"]}
        with self.assertRaisesRegex(ValueError, "kana-headed support spelling"):
            support_spelling(self.row, meta, self.text, "又")

    def test_rejects_spelling_absent_from_article(self):
        with self.assertRaisesRegex(ValueError, "kana-headed support spelling"):
            support_spelling(self.row, self.meta, "Hiragana is usual.", "又")

    def test_kanji_headed_variant_requires_shared_sense_for_both_spellings(self):
        meta = {"word": "落ちる", "reading": "おちる", "kanji": ["落"]}
        row = {"article": "words/落ちる.md", "spelling": "墜ちる", "senseNumber": 1}
        entry = ET.fromstring("""<entry><k_ele><keb>落ちる</keb></k_ele>
            <k_ele><keb>墜ちる</keb></k_ele><r_ele><reb>おちる</reb></r_ele>
            <sense><gloss>fall</gloss></sense></entry>""")
        self.assertEqual(support_spelling(row, meta, "墜ちる", "墜", [entry]), "墜ちる")
        ET.SubElement(entry.find("sense"), "stagk").text = "落ちる"
        with self.assertRaisesRegex(ValueError, "shared reading and sense"):
            support_spelling(row, meta, "墜ちる", "墜", [entry])

    def test_rejects_spelling_without_mapped_kanji(self):
        with self.assertRaisesRegex(ValueError, "kana-headed support spelling"):
            support_spelling(self.row, self.meta, self.text, "叔")


class N1BatchSupplementaryMappingTest(unittest.TestCase):
    def setUp(self):
        self.members = {"唄"}
        self.baseline_files = {"kanji/伯.md": "伯", "kanji/画.md": "画"}
        self.member_mapping = {"kanji": "唄", "article": "words/子守唄.md"}

    def test_accepts_mappings_for_an_existing_out_of_batch_card(self):
        supplementary = [
            {"kanji": "伯", "article": "words/画伯.md"},
            {"kanji": "画", "article": "words/画伯.md"},
        ]
        rows, pairs = support_mapping_rows(
            [self.member_mapping], supplementary, self.members, self.baseline_files)
        self.assertEqual(len(rows), 3)
        self.assertEqual(pairs, {
            ("唄", "words/子守唄.md"),
            ("伯", "words/画伯.md"),
            ("画", "words/画伯.md"),
        })

    def test_rejects_supplementary_mapping_without_a_baseline_card(self):
        with self.assertRaisesRegex(ValueError, "supplementary support mapping"):
            support_mapping_rows(
                [self.member_mapping],
                [{"kanji": "伯", "article": "words/画伯.md"}],
                self.members,
                {"kanji/画.md": "画"})

    def test_rejects_supplementary_mapping_for_a_batch_member(self):
        with self.assertRaisesRegex(ValueError, "supplementary support mapping"):
            support_mapping_rows(
                [self.member_mapping],
                [{"kanji": "唄", "article": "words/唄.md"}],
                self.members,
                self.baseline_files)

    def test_rejects_duplicate_reciprocal_pair(self):
        with self.assertRaisesRegex(ValueError, "Duplicate reciprocal mapping"):
            support_mapping_rows(
                [self.member_mapping],
                [
                    {"kanji": "伯", "article": "words/画伯.md"},
                    {"kanji": "伯", "article": "words/画伯.md"},
                ],
                self.members,
                self.baseline_files)


if __name__ == "__main__":
    unittest.main()
