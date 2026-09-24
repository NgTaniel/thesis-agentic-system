import { useState } from 'react'
// import heroImg from './assets/hero.png'
// import reactLogo from './assets/react.svg'
// import viteLogo from './assets/vite.svg'
import './App.css'
import Sidebar from './components/Sidebar'
import Chatbox from './components/Chatbox'

const App = () => {

  return (
    <>
    <div className='h-screen w-screen'>
      <div className='bg-radial from-[#131441] to-black h-full relative'>
        <div className='absolute left-0 top-0 h-full z-9'>
          <Sidebar />

        </div>
      <main className='h-full flex flex-col items-center justify-center gap-5'>
        <h1 className='text-white text-5xl'>Welcome </h1>
        <Chatbox />
      </main>
      </div>
    </div>
    </>
  )
}

export default App
