import { useParams } from 'react-router-dom'
import { useState, useEffect, useRef } from 'react'
import { getProject, navigateStage, submitAnswer } from '../api/api';
import type { ProjectResponse } from '../api/api';
import Chatbox from '../components/Chatbox';
import CriteriaStage from '../components/CriteriaStage';
import ArtefactPanel from '../components/Artefacts';
import Sidebar from '../components/Sidebar';

const ThreadPage = () => {
  const {threadId} = useParams<{ threadId: string }>();
  const bottomRef = useRef<HTMLDivElement>(null); 
  
  const [project, setProject] = useState<ProjectResponse | null>(null);
  const [sending, setSending] = useState(false);
  
  useEffect(() => {
    if (threadId) {
      getProject(threadId).then(setProject)
    }
  }, [threadId]);

  // autoscroll to recent inputs and responses
  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "auto", block: "end"});
  }, [project?.history.length, sending, project?.stage])
  
  async function send(answer:string) {
    if (!threadId) {
      return
    }
    setSending(true);
    try {
      setProject(await submitAnswer(threadId, answer));
      
    } finally {
      setSending(false);
    }
  
  }

  // async function navigate(stage: string) {
  //   if (!threadId) {
  //     return;
  //   }

  //   setProject(await navigateStage(threadId, stage));
  // }

  return (
    <>
    <div className='bg-radial from-[#131441] to-black h-screen w-screen flex'>
      <Sidebar />
      {!project ? (
        <p className='text-white'>Loading...</p>
      ) : (
        <div className='flex max-w-7xl mx-auto w-full p-5 gap-8'>
          <div className='flex flex-col gap-4 flex-1 h-full py-5'>
            {project.project_complete ? (
              <div className='flex-1 overflow-y-auto flex flex-col gap-4 pr-5 [scrollbar-width:thin] [scrollbar-color:rgba(255,255,255,0.3)_transparent]'>
                <p className='text-green-400 text-sm uppercase tracking-wide'>
                  Project completed
                </p>
                <p className='text-white text-xl max-w-2xl'>
                  {project.question}
                </p>

                {["problem", "persona", "journey", "scope"].map(key => (
                  <div key={key} className='max-w-2xl border-t border-white/20 pt-5'>
                    <p className='text-white/50 text-sm uppercase tracking-wide mb-2'>
                      {key}
                    </p>
                    <p className='text-white'>{project.artefacts[key]}</p>
                  </div>
                ))}
              </div>

            ):project.stage_complete ? (
              <>
              <div className='flex-1 overflow-y-auto flex flex-col gap-4 pr-5 [scrollbar-width:thin] [scrollbar-color:rgba(255,255,255,0.3)_transparent]'>
                <p className='text-green-400 text-lg font-bold uppercase tracking-wide'>Stage complete</p>

                {project.history.map((his, index) => (
                  <div key={index} className={his.role === "student" ? "self-end max-w-xl" : "max-w-2xl"}>
                    <p className={his.role === "student" ? "text-white bg-white/20 rounded-2xl px-4 py-3" : "text-white"}>
                      {his.text}
                    </p>
                  </div>
                ))}

                {/* bottom anchor element */}
                <div ref={bottomRef} />
              </div>

              <button 
                onClick={() => send('continue')}
                disabled={sending}
                className='self-start rounded-lg border border-green-600 px-6 py-3 text-white cursor-pointer hover:bg-green-600/20'
                >
                Continue
              </button>

              {/* <div className='pt-5 flex flex-col gap-3'>
                <CriteriaStage verdict={project.verdict} stage={project.stage} />
              </div> */}
              </>
            ):(
              <>
              {/* scroll-back */}
              <p className='text-white text-lg font-bold uppercase tracking-wide'>{project.stage}</p>
              {project.intro && <p className='text-white/70 text-sm max-w-2xl'>{project.intro}</p>}
              {/* <p className='text-white text-xl max-w-2xl border-b border-white/20 pb-5'>{project.question}</p> */}
              
              <div className='flex-1 overflow-y-auto flex flex-col gap-4 pr-5 [scrollbar-width:thin] [scrollbar-color:rgba(255,255,255,0.3)_transparent]'>
                {project.history.map((his, index) => (
                  <div key={index} className={his.role === "student" ? "self-end max-w-xl" : "max-w-2xl"}>
                    <p className={his.role === "student" ? "text-white bg-white/20 rounded-2xl px-4 py-3" : "text-white"}>
                      {his.text}
                    </p>
                  </div>
                ))}

                {sending && 
                  <p className='text-white text-lg animate-pulse font-medium'>
                    Reviewing your answer...
                  </p>
                }

                {/* bottom anchor element */}
                <div ref={bottomRef} />
              </div>

              <Chatbox onSubmit={send} disabled={sending} placeholder={project.placeholder} />
              {/* <div className='pt-5 flex flex-col gap-3'>
                <CriteriaStage verdict={project.verdict} stage={project.stage} />
              </div> */}
              </>
            )}
            </div>
          <aside className='flex flex-col w-80 shrink-0 gap-5'>
            <CriteriaStage verdict={project.verdict} stage={project.stage} />
            <ArtefactPanel artefacts={project.artefacts} verdicts={project.verdicts} stage={project.stage} />
          </aside>
        </div>
      )}
    </div>
    </>
  )
}

export default ThreadPage;