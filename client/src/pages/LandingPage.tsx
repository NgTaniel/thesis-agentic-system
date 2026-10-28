import { Routes, useNavigate } from "react-router-dom"

// import './App.css'
import Sidebar from '../components/Sidebar'
import Chatbox from '../components/Chatbox'
import { createProject, submitAnswer } from "../api/api";


const LandingPage = () => {
  const navigate = useNavigate();
  
  async function start(answer: string) {
    const proj = await createProject()
    await submitAnswer(proj.thread_id, answer)
    navigate(`/project/${proj.thread_id}`)
  }
  
  return (
    <div className='h-screen w-screen'>
      <div className='bg-radial from-[#131441] to-black h-full relative'>
        <div className='absolute left-0 top-0 h-full w-60 '>
          <Sidebar />

        </div>
        <main className='flex flex-col h-full items-center justify-center'>
          <div className='flex flex-col w-full max-w-3xl px-4 gap-6'>
            <h1 className='text-white text-5xl text-center'>Welcome</h1>
            <h1 className='text-white text-2xl text-center'>Begin a new project here or pick up from where you left off earlier</h1>
            <Chatbox onSubmit={start}/>
          </div>
        </main>
      </div>
    </div>
  )
}

export default LandingPage;