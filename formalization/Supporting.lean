import Lean

set_option autoImplicit false

namespace ScheduleColors

inductive Reaches {V : Type} (edge : V → V → Prop) (root : V) : V → Prop
  | start : Reaches edge root root
  | step {u v : V} : Reaches edge root u → edge u v → Reaches edge root v

/-- A loop gives the first unit vector. Along each edge its sum with the new
endpoint is an available column, so the new unit vector lies in the span. -/
theorem reachedUnits {V A : Type} [Add A] (edge : V → V → Prop) (root : V)
    (unit : V → A) (available : A → Prop)
    (rootColumn : available (unit root))
    (edgeColumn : ∀ u v, edge u v → available (unit u + unit v))
    (subtract : ∀ x y, available x → available (x + y) → available y)
    {v : V} (path : Reaches edge root v) : available (unit v) := by
  induction path with
  | start => exact rootColumn
  | step _ edgeWitness previous => exact subtract _ _ previous (edgeColumn _ _ edgeWitness)

end ScheduleColors

#print axioms ScheduleColors.reachedUnits
