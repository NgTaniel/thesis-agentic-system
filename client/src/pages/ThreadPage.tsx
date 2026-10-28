import { useParams } from 'react-router-dom'
import { useState, useEffect } from 'react'
import { getProject, submitAnswer } from '../api/api';
import type { ProjectResponse } from '../api/api';
import Chatbox from '../components/Chatbox';


const ThreadPage = () => {
  const {threadId} = useParams<{ threadId: string }>();
  
  const [project, setProject] = useState<ProjectResponse | null>(null);
  
  useEffect(() => {
    if (threadId) {
      getProject(threadId).then(setProject)
    }
  }, [threadId]);
  
  async function send(answer:string) {
    if (!threadId) {
      return
    }
  
    setProject(await submitAnswer(threadId, answer));
  }

  return (
    <>
    <div className='bg-radial from-[#131441] to-black p-5 h-screen w-screen'>
      {!project ? (
        <p className='text-white'>Loading...</p>
      ) : (
        <div className='flex flex-col mx-auto gap-5'>
          <p className='text-white text-md'>{project.stage}</p>
          <p className='text-white text-xl'>{project.question}</p>
          <Chatbox onSubmit={send} />

        </div>
      )}
    </div>
    </>
  )
}

export default ThreadPage;