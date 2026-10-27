import { useState } from 'react'
// import heroImg from './assets/hero.png'
// import reactLogo from './assets/react.svg'
// import viteLogo from './assets/vite.svg'
import './App.css'

import { Route, Routes } from 'react-router-dom'
import LandingPage from './pages/LandingPage'

const App = () => {

  return (
    <>
    <Routes>
      <Route path='/' element={<LandingPage />} />
    </Routes>
    </>
  )
}

export default App
