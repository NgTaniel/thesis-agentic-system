import type { Verdict } from "../api/api";
import { CheckCircleFill, Circle } from "react-bootstrap-icons"

interface CriteriaProps {
  verdict: Verdict | null;
  stage: string | null;
}

const LABELS: Record<string, string> = {
  is_problem_not_solution: "Describes a problem, not a solution",
  has_specific_user: "Names a specific user group",
  has_current_pain: "Describe what goes wrong today",
  has_consequence: "States the cost of not solving it",

  is_grounded_in_problem: "Grounded in the stated problem",
  has_goal: "States what they want to achieve",
  has_frustration: "Describes a specific frustration",

  describes_state: "Describes what happens today",
  sequential_steps: "Steps follow a clear order",
  breakdown: "Identifies where it breaks down",

  has_moscow_split: "Every feature is categorised",
  bounded_list: "Must-have list is realistic",
  problem_traceability: "Each must-have traces to the problem",
  untraceable_features: "Identifies which features do not have traces to the problem",
};

const STAGE_CRITERIA: Record<string, string[]> = {
  problem: ["is_problem_not_solution", "has_specific_user", "has_current_pain", "has_consequence"],
  persona: ["is_grounded_in_problem", "has_goal", "has_frustration"],
  journey: ["describes_state", "sequential_steps", "breakdown"],
  scope: ["has_moscow_split", "bounded_list", "problem_traceability"],
}

const CriteriaStage = ({ verdict, stage }: CriteriaProps) => {
  const names = stage ? STAGE_CRITERIA[stage] : undefined
  if (!names) {
    return null
  }

  return (
    <div className="flex flex-col gap-2">
      <p className="text-white/70 text-md font-bold uppercase tracking-wide">What the agent checks:</p>
      <ul className="flex flex-col gap-2">
        {names.map((name) => {
          const passed = verdict?.[name] === true;
          const failed = verdict?.fail_criterion === name;
          const colour = passed ? "text-green-400" : failed ? "text-amber-400" : "text-white/60";
        
          return (
            <li key={name} className={`${colour} flex items-center gap-2`}>
              {passed ? <CheckCircleFill />  : <Circle /> } {LABELS[name] ?? name.replace(/_/g, " ")}
            </li>
          )
        })}

      </ul>
    </div>
  )
}

export default CriteriaStage;