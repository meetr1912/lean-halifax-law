/-!
# Halifax by-law catalogue: exact checks

A projection of the Halifax Regional Municipality's published by-law
catalogue (halifax.ca/city-hall/legislation-by-laws). Records are kept
as strings, exactly as the source page prints them. `Snapshot.lean` is
generated from `data/catalogue.csv` and its theorem is checked by Lean's
kernel.

Nothing here interprets a by-law. The checks are structural: numbers are
unique within each category, every record has a source URL, and the
category totals add up to the row count. Number collisions *across*
categories (Dartmouth and the Regional Municipality both publish an
`M-200`, for example) are expected and are reported by the Python layer
rather than asserted away.
-/

namespace HalifaxLaw.Catalogue

/-- One row of the published catalogue. `url` is the instrument's own
page on halifax.ca, which links the authoritative PDF. -/
structure Record where
  number : String
  name : String
  category : String
  url : String
  deriving DecidableEq, Repr

abbrev Records := List Record

/-- No two records of the same category share a by-law number.
Categories are separate legal orders (regional, Dartmouth, Bedford,
Halifax County, old Halifax, administrative orders), so the same number
may legitimately occur in two of them. -/
def uniqueWithinCategory (rs : Records) : Bool :=
  (rs.map (·.category)).eraseDups.all fun category =>
    let inCategory := rs.filter (fun r => r.category == category)
    (inCategory.map (·.number)).eraseDups.length == inCategory.length

/-- Every record points at a source page. -/
def allHaveUrl (rs : Records) : Bool :=
  rs.all (fun r => !r.url.isEmpty)

def countIn (category : String) (rs : Records) : Nat :=
  (rs.filter (fun r => r.category == category)).length

/-- The facts a snapshot theorem states exactly. -/
structure Audit where
  uniqueWithinCategory : Bool
  allHaveUrl : Bool
  rows : Nat
  hrm : Nat
  dartmouth : Nat
  halifaxOrdinances : Nat
  bedford : Nat
  halifaxCounty : Nat
  administrativeOrders : Nat
  streetClosures : Nat
  landUse : Nat
  deriving DecidableEq, Repr

def audit (rs : Records) : Audit :=
  { uniqueWithinCategory := uniqueWithinCategory rs
    allHaveUrl := allHaveUrl rs
    rows := rs.length
    hrm := countIn "Halifax Regional Municipality By-laws" rs
    dartmouth := countIn "City of Dartmouth By-laws" rs
    halifaxOrdinances := countIn "City of Halifax Ordinances" rs
    bedford := countIn "Town of Bedford By-laws" rs
    halifaxCounty := countIn "Halifax County Municipality By-laws" rs
    administrativeOrders := countIn "Administrative Orders" rs
    streetClosures := countIn "Administrative Order Street Closures" rs
    landUse := countIn "Land Use By-laws" rs }

end HalifaxLaw.Catalogue
