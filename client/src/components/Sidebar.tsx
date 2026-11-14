import { useParams, useNavigate, Link } from 'react-router-dom'
import { useState, useEffect } from 'react'
import { getProjectList, type ProjectSummary } from '../api/api'
import { Plus } from 'react-bootstrap-icons'

const Sidebar = () => {
  const navigate = useNavigate()
  const { threadId } = useParams<{threadId: string}>()

  const [project, setProject] = useState<ProjectSummary[]>([])

  useEffect(() => {
    getProjectList().then(setProject).catch(() => setProject([]))
  }, [threadId])

  return (
    <>
    <aside className="w-60 shrink-0 h-full flex flex-col gap-3 p-4 border-r border-white/80 bg-white/10">
      <button onClick={() => navigate("/")} className="flex rounded-lg cursor-pointer border border-white/50 py-2 text-white text-sm text-center hover:bg-white/20 mt-10">
        <Plus className="w-5 h-5 mx-4" />
        New project
      </button>

      <p className="text-white/60 text-md tracking-wide mt-2">Recent</p>
      <div className="flex flex-col gap-2 overflow-y-auto">
        {project.map((p) => (
          <Link 
            key={p.thread_id} 
            to={`/project/${p.thread_id}`}
            className={`rounded px-3 py-3 text-sm truncate ${p.thread_id === threadId ? "bg-white/20 text-white" : "text-white/70 hover:bg-white/10"}`}
          >
            {p.name}
          </Link>
        ))}
      </div>

    </aside>
    </>
  )
}

export default Sidebar