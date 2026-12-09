<!-- GENERATED - do not edit. Produced by tools/charter_links.py --refresh. -->

# Charter cross-reference inventory (draft)

Source: [Halifax Regional Municipality Charter](https://nslegislature.ca/sites/default/files/legc/statutes%20HTML/halifax%20regional%20municipality%20charter.htm),
S.N.S. 2008, c. 39, consolidated HTML. Frozen snapshot:
`data/raw/charter.html` (SHA-256 `fcedec596db0918c03f89e1b3d258bc299667bb6061ae0e325f77bc3e8fe549f`).

Main body only: the text before the first `SCHEDULE`. Targets are
resolved against the main-body section numbers in
`data/charter-sections.csv` (452 distinct printed numbers).

This note is a reading aid, not an official consolidation and not legal
advice.

## Totals

- references: 187
- distinct target sections: 94
- resolved to a main-body section: 158
- unresolved: 0
- references to another statute: 29

Each reference record has `order` (1-based, document order), `offset`
(start of the reference keyword in `data/raw/charter.html`), `kind`,
`target_section`, `target_chain`, a cleaned `context` quote, and
`status` (`resolved`, `unresolved` or `external`).

## Reference kinds

| kind | references | distinct target sections |
| --- | --- | --- |
| section | 115 | 65 |
| subsection | 63 | 31 |
| clause | 9 | 8 |
| paragraph | 0 | 0 |

## Ten most-referenced sections

Resolved references only; ranges are expanded.

| section | references |
| --- | --- |
| 80 | 16 |
| 50 | 7 |
| 188 | 6 |
| 71 | 5 |
| 223B | 5 |
| 81 | 4 |
| 245 | 4 |
| 247 | 4 |
| 250 | 4 |
| 264 | 4 |

## Unresolved targets

These target numbers are not among the main-body section starts. A
target may legitimately be in a Schedule: schedules were excluded from
this inventory. Some may be repealed, renumbered or misprinted.

None.

The references to other statutes below are also not resolved to this
Charter; they are listed separately because their target is known to
be another instrument rather than a missing section.

## References to other statutes

Detected by an Act, Code, Regulation or Schedule name directly after
the reference. They are outside this Charter and are not counted as
resolved even when the number happens to exist here.

- `461` (4 references) - e.g. "...any municipal body of the Municipality, as that term is defined in Section 461 of the Municipal Government Act , or person or body corporate receiving a grant from the Municipality, to..."
- `15` (2 references) - e.g. "...area overlaps with a special planning area created pursuant to subsection 15(1) of the Housing in [ the ] Halifax Regional Municipality Act ,..."
- `34` (2 references) - e.g. "...be filed at some later time. (6) Notwithstanding subsection 34(1) of the Energy and Regulatory Boards Act , (a) the Board shall, by..."
- `41` (2 references) - e.g. "...is permitted within municipal parks. (2) Where subsection 41(2) or 42(2) of the Traffic Safety Act requires that signs be erected to make effective a..."
- `42` (2 references) - e.g. "...is permitted within municipal parks. (2) Where subsection 41(2) or 42(2) of the Traffic Safety Act requires that signs be erected to make effective a..."
- `45A` (2 references) - e.g. "...assessed value of which is less than its assessed value pursuant to Section 45A of the Assessment Act in the fiscal year set out in the policy, including..."
- `78` (2 references) - e.g. "...aside for the owner of a lot referred to in subsection (3) or subsection 78(5) of the Municipal Government Act , the grantee of the lot or person for whom the..."
- `1` (1 reference) - e.g. "...counted for purposes of calculating the "funding enrolment" under Section 1 of Schedule "A" of the Governor in Council Education Act Regulations made under..."
- `9` (1 reference) - e.g. "...the powers and authorities of the General Manager set out in Sections 9 and 10 of the Halifax Regional Water Commission Act in respect of the district energy..."
- `10` (1 reference) - e.g. "...the powers and authorities of the General Manager set out in Sections 9 and 10 of the Halifax Regional Water Commission Act in respect of the district energy..."
- `29` (1 reference) - e.g. "...property tax 98 (1) An owner of land to which Section 29 of the Assessment Act applies shall annually pay to the Municipality in which..."
- `45` (1 reference) - e.g. "...exempt from seizure 134 Articles that are exempt from seizure under Section 45 of the Judicature Act are exempt from seizure under a warrant issued under Section..."
- `49A` (1 reference) - e.g. "...The Council may make by-laws, not inconsistent with Sections 49A and 49B of the Municipal Elections Act , respecting contributions and expenses for the..."
- `49B` (1 reference) - e.g. "...The Council may make by-laws, not inconsistent with Sections 49A and 49B of the Municipal Elections Act , respecting contributions and expenses for the..."
- `61` (1 reference) - e.g. "...have been modified or discharged for offending public policy under subsection 61(1) of the Land Registration Act and a certified copy of the decision of the Chief..."
- `77` (1 reference) - e.g. "...change in use tax is payable by the transferor of land referred to in subsection (4) or subsection 77(4) of the Municipal Government Act in accordance with this Section if, within..."
- `87` (1 reference) - e.g. "...was an eligible commercial property, (ii) is designated as a contaminated site pursuant to subsection 87(1) of the Environment Act , and (iii) is the subject of an agreement..."
- `89` (1 reference) - e.g. "...and (iii) is the subject of an agreement entered into pursuant to clause 89(1)(b) of the Environment Act ; (d) "eligible property" means an..."
- `473` (1 reference) - e.g. "...(6) does not apply to information disclosed pursuant to subsection (4) or subsection 473(2) of the Municipal Government Act . 2008, c. 39, s. 19;..."
- `520` (1 reference) - e.g. "...of land. (2) Regulations made pursuant to Section 520 of the Municipal Government Act are regulations pursuant to subsection (1) to..."

## Method and limits

- Forms parsed: `Section N`, `subsection N(c)`, `clause N(c)(c)`,
  `paragraph N(c)(c)`, the plural variants, and lists and ranges
  (`Sections 49 to 53`, `subsections 80(1) and (3)`).
- `subclause` is recorded with kind `clause`; `subparagraph` with kind
  `paragraph`. No `paragraph` reference occurs in this snapshot.
- 663 `s.` / `ss.` tokens are amendment citations
  ("2008, c. 39, s. 2") and are skipped; a prose form such as
  `s. 18(3)` would be parsed.
- 343 keyword occurrences had no section number
  (`subsection (4)`, `this Section`) and are skipped: they point
  inside the enclosing section, not to another one.
- Resolution is at section level only. The subsection chain is recorded
  as printed but is not checked against the text.
- Section ranges are expanded over the printed numbers between the
  endpoints, so `Sections 247 to 251` includes `250A` and `251A`.
- Schedule-letter references (`Schedule D`) carry no section number
  and are not inventoried.
- Offsets are into `data/raw/charter.html`, the same coordinate system
  as `data/charter-sections.csv`.
