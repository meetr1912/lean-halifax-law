/-!
# Halifax by-law catalogue: exact checks

A projection of the Halifax Regional Municipality's published by-law
catalogue (halifax.ca/city-hall/legislation-by-laws). Records are kept
as strings, exactly as the source page prints them. The generated
shards under `HalifaxLaw/Catalogue/` contain the snapshot itself, and
their theorems are checked by Lean's kernel.

Nothing here interprets a by-law. The checks are structural: numbers
are unique, every record has a source URL, and the category totals add
up to the row count.
-/

namespace HalifaxLaw.Catalogue

/-- One row of the published catalogue. `url` is the by-law's own page
on halifax.ca, which links the authoritative PDF. -/
structure Record where
  number : String
  name : String
  category : String
  url : String
  deriving DecidableEq, Repr

abbrev Records := List Record

/-- No two records share a by-law number. -/
def numbersUnique (rs : Records) : Bool :=
  (rs.map (·.number)).eraseDups.length == rs.length

/-- Every record points at a source page. -/
def allHaveUrl (rs : Records) : Bool :=
  rs.all (fun r => !r.url.isEmpty)

def countIn (category : String) (rs : Records) : Nat :=
  (rs.filter (fun r => r.category == category)).length

/-- The facts a shard's kernel-checked theorem states exactly. -/
structure Audit where
  numbersUnique : Bool
  allHaveUrl : Bool
  rows : Nat
  hrm : Nat
  dartmouth : Nat
  bedford : Nat
  halifaxCounty : Nat
  deriving DecidableEq, Repr

def audit (rs : Records) : Audit :=
  { numbersUnique := numbersUnique rs
    allHaveUrl := allHaveUrl rs
    rows := rs.length
    hrm := countIn "Halifax Regional Municipality By-laws" rs
    dartmouth := countIn "City of Dartmouth By-laws" rs
    bedford := countIn "Town of Bedford By-laws" rs
    halifaxCounty := countIn "Halifax County Municipality By-laws" rs }

def emptyAudit : Audit := ⟨true, true, 0, 0, 0, 0, 0⟩

def Audit.combine (a b : Audit) : Audit :=
  ⟨a.numbersUnique && b.numbersUnique, a.allHaveUrl && b.allHaveUrl,
   a.rows + b.rows, a.hrm + b.hrm, a.dartmouth + b.dartmouth,
   a.bedford + b.bedford, a.halifaxCounty + b.halifaxCounty⟩

def aggregate (xs : List Audit) : Audit := xs.foldl Audit.combine emptyAudit

end HalifaxLaw.Catalogue
