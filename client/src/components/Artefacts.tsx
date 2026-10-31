
interface ArtefactProps {
  artefacts: Record<string, string>;
  stage: string | null;
}

const STAGE = [
  {key: "problem", label: "Problem"},
  {key: "persona", label: "Persona"},
  {key: "journey", label: "User journey"},
  {key: "scope", label: "Scope"},
]

const ArtefactPanel = ({ artefacts, stage }: ArtefactProps) => {
  return (
    <aside className="w-70 flex flex-col shrink-0 gap-3">
      <p className="text-white/60 text-xs uppercase tracking-wide">
        Your project
      </p>

      {STAGE.map(({key, label}) => {
        const complete = Boolean(artefacts[key])
        const active = stage === key

        return (
          <div key={key} className={`rounded-lg border p-4 ${active ? "border-green-500 bg-green-500/5" : complete ? "border-white/30" : "border-white/20 opacity-50"}`}>
            <p className="text-white text-sm font-medium">{label}</p>
            <p className="text-white text-xs mt-2 line-clamp-3">{artefacts[key] ?? "not started"}</p>
          </div>
        )
      })}
    </aside>
  )
}

export default ArtefactPanel;