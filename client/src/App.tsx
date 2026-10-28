import { useState } from 'react'
// import heroImg from './assets/hero.png'
// import reactLogo from './assets/react.svg'
// import viteLogo from './assets/vite.svg'
import './App.css'

import { Route, Routes } from 'react-router-dom'
import LandingPage from './pages/LandingPage'
import Workpage from './pages/WorkPage'

const App = () => {

  return (
    <>
    <Routes>
      <Route path='/' element={<LandingPage />} />
      <Route path='/project/:threadId' element={<Workpage />} />
    </Routes>
    </>
  )
}

export default App
