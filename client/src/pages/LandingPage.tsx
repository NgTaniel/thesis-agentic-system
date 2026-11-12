import { Routes, useNavigate } from "react-router-dom"
import { useState } from "react"
import Sidebar from '../components/Sidebar'
import Chatbox from '../components/Chatbox'
import { createProject, submitAnswer } from "../api/api";


const LandingPage = () => {
  const navigate = useNavigate();

  const [begin, setBegin] = useState(false)
  
  async function start(answer: string) {
    setBegin(true)
    try {
      const proj = await createProject()

      await submitAnswer(proj.thread_id, answer)
      navigate(`/project/${proj.thread_id}`)
    } catch (error) {
      setBegin(false)
    }
  }
  
  return (
    <div className='h-screen w-screen'>
      <div className='bg-radial from-[#131441] to-black h-full relative'>
        <div className='absolute left-0 top-0 h-full w-60 '>
          <Sidebar />

        </div>
        <main className='flex flex-col h-full items-center justify-center'>
          <div className='flex flex-col w-full max-w-3xl px-4 gap-6'>
            <h1 className='text-white text-5xl text-center font-bold'>Design your ideal project, step-by-step</h1>
            <h2 className='text-white text-xl text-center mx-auto max-w-2xl'>
              An agent works through Design Thinking with you, by framing the problem, building a persona, 
              mapping the journey and setting your scope. It will not write your answers and instead, asks questions 
              until each piece holds up
            </h2>
            <h2 className='text-white text-base text-center'>Start by describing what you want to build, or a problem you've found</h2>
            <Chatbox onSubmit={start} disabled={begin}/>

            {begin && (
              <p className='text-center text-white text-lg animate-pulse font-medium'>
                Getting started with your project...
              </p>
            )}
          </div>
        </main>
      </div>
    </div>
  )
}

export default LandingPage;