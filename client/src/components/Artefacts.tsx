import type { Verdict } from "../api/api";
import { Check2Square } from "react-bootstrap-icons";

interface ArtefactProps {
  artefacts: Record<string, string>;
  verdicts: Record<string, Verdict>;
  stage: string | null;
  onNavigate: (stage: string) => void;
}

const STAGE = [
  {key: "problem", label: "Problem"},
  {key: "persona", label: "Persona"},
  {key: "journey", label: "User journey"},
  {key: "scope", label: "Scope"},
]

const ArtefactPanel = ({ artefacts, verdicts, stage, onNavigate }: ArtefactProps) => {
  
  return (
    <aside className="w-70 flex flex-col shrink-0 gap-3">
      <p className="text-white/60 text-xs uppercase tracking-wide">
        Your project
      </p>

      {STAGE.map(({key, label}) => {
        const complete = verdicts[key]?.fail_criterion === null
        const active = stage === key
        
        const clickable = complete && !active

        return (
          <div key={key} onClick={() => clickable && onNavigate(key)} className={`rounded-lg border p-4 cursor-pointer ${clickable ? "border-green-500 bg-green-500/5" : complete ? "border-white/30" : "border-white/20 opacity-50"}`}>
            <p className="text-white text-sm font-medium">{complete && <Check2Square className="text-green-400" />} {label}</p>
            <p className="text-white text-xs mt-2 line-clamp-3">{artefacts[key] ?? "not started"}</p>
          </div>
        )
      })}
    </aside>
  )
}

export default ArtefactPanel;