// import { useState } from 'react'
// import heroImg from './assets/hero.png'
// import reactLogo from './assets/react.svg'
// import viteLogo from './assets/vite.svg'

import { Route, Routes } from 'react-router-dom'
import LandingPage from './pages/LandingPage'
import ThreadPage from './pages/ThreadPage'

const App = () => {

  return (
    <>
    <Routes>
      <Route path='/' element={<LandingPage />} />
      <Route path='/project/:threadId' element={<ThreadPage />} />
    </Routes>
    </>
  )
}

export default App
