# Moscow criteria for requirements 
 
## has_moscow_split
Every feature is assigned to exactly one category: Must have, Should have, Could have or Won't have. These are relevant for the problem and a list without categorisation, or features assigned to more than one category fails this criterion.

A Must have means the project fails without this feature.

A Should have implies that this feature is important but the project can still deliver value without it.

A Could have is a desirable feature if time permits.

A Won't have feature implies that it is out of scope for this iteration and stage.

This criterion is satisfied once every feature carries exactly one category. It does not require a minimum number of features, nor that every category is used.
    
## bounded_list
The Must have feature list is achievable within the bounded timeline. A list that has majority of features being Must haves indicates that the student has not made clear prioritisation decisions.

This criterion is satisfied when the Must have list is a minority of the total and plausible for the timeline. It does not require effort estimates or dates.

## problem_traceability
ASSESS ONLY the Must have features. Ignore Should have, Could have and Won't have entirely when judging this criterion.

Each Must have feature addresses part of the stated problem. A feature that does not solve any part of the current problem is outside of the scope, regardless of how useful it might be.

This criterion is addressed when the Must have can be connected to the problem statement. Features in lower categories are not assessed here.

## untraceable_features
Name any MUST HAVE features that cannot be connected to the problem statement, so the student can justify them or move them to a lower category.

Do not list Should have, Could have or Won't have features here.

Leave this list empty if every Must have feature traces to the problem.
