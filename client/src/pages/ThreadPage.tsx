import { useParams } from 'react-router-dom'
import { useState, useEffect } from 'react'
import { getProject, navigateStage, submitAnswer } from '../api/api';
import type { ProjectResponse } from '../api/api';
import Chatbox from '../components/Chatbox';
import CriteriaStage from '../components/CriteriaStage';
import ArtefactPanel from '../components/Artefacts';

const ThreadPage = () => {
  const {threadId} = useParams<{ threadId: string }>();
  
  const [project, setProject] = useState<ProjectResponse | null>(null);
  const [sending, setSending] = useState(false);
  
  useEffect(() => {
    if (threadId) {
      getProject(threadId).then(setProject)
    }
  }, [threadId]);
  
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
    <div className='bg-radial from-[#131441] to-black p-5 min-h-screen w-screen flex items-center'>
      {!project ? (
        <p className='text-white'>Loading...</p>
      ) : (
        <div className='flex max-w-6xl mx-auto w-full gap-8'>
          <div className='flex flex-col gap-5 flex-1'>
            {project.stage_complete ? (
              <>
              <p className='text-green-400 text-sm uppercase tracking-wide'>Stage complete</p>
              <p className='text-white text-xl max-w-2xl border-b border-white/20 pb-5'>{project.question}</p>
              <CriteriaStage verdict={project.verdict} stage={project.stage} />

              <button 
                onClick={() => send('continue')}
                disabled={sending}
                className='self-start rounded-lg border border-green-600 px-6 py-3 text-white cursor-pointer hover:bg-green-600/20'
                >
                Continue
              </button>
              </>
            ):(
              <>
              <p className='text-white text-sm uppercase tracking-wide'>{project.stage}</p>
              {project.intro && <p className='text-white/70 text-sm max-w-2xl'>{project.intro}</p>}
              <p className='text-white text-xl max-w-2xl border-b border-white/20 pb-5'>{project.question}</p>

              <CriteriaStage verdict={project.verdict} stage={project.stage} />

              {sending && 
                <p className='text-white text-lg animate-pulse font-medium'>
                  Reviewing your answer...
                </p>
              }
              <Chatbox onSubmit={send} disabled={sending} initial={project.artefacts[project.stage ?? ""] ?? ""} placeholder={project.placeholder} />

              </>
            )}
            </div>
            <ArtefactPanel artefacts={project.artefacts} verdicts={project.verdicts} stage={project.stage} />

        </div>
      )}
    </div>
    </>
  )
}

export default ThreadPage;