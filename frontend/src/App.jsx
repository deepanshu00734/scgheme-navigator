import { BrowserRouter, Routes, Route } from 'react-router-dom'
import Navbar from './components/Navbar'
import Landing from './pages/Landing'
import Chat from './pages/Chat'
import Schemes from './pages/Schemes'
import Profile from './pages/Profile'
import ChatWidget from './components/ChatWidget'

function App() {
  return (
    <BrowserRouter>
      <Navbar />
      <Routes>
        <Route path="/" element={<Landing />} />
        <Route path="/chat" element={<Chat />} />
        <Route path="/schemes" element={<Schemes />} />
        <Route path="/profile" element={<Profile />} />
      </Routes>
      <ChatWidget />
    </BrowserRouter>
  )
}

export default App