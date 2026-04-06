import { useEffect, useRef, useState } from 'react'
import axios from 'axios'

const defaultProfile = {
  name: 'User',
  age: 25,
  occupation: 'any',
  category: 'general',
  state: 'all',
  income: 200000,
}

function ChatWidget() {
  const [open, setOpen] = useState(false)
  const [loading, setLoading] = useState(false)
  const [input, setInput] = useState('')
  const [messages, setMessages] = useState([
    {
      role: 'assistant',
      text: 'Namaste! Main aapki help ke liye ready hoon. Kisi bhi scheme ke baare mein poochho.',
    },
  ])
  const bottomRef = useRef(null)

  useEffect(() => {
    if (!open) return
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages, open])

  const sendMessage = async () => {
    if (!input.trim() || loading) return
    const text = input.trim()
    setMessages((prev) => [...prev, { role: 'user', text }])
    setInput('')
    setLoading(true)

    let userProfile = defaultProfile
    try {
      const raw = localStorage.getItem('userProfile')
      if (raw) userProfile = { ...defaultProfile, ...JSON.parse(raw) }
    } catch {
      userProfile = defaultProfile
    }

    try {
      const res = await axios.post('http://127.0.0.1:8000/api/chat', {
        question: text,
        user_profile: userProfile,
      })
      setMessages((prev) => [...prev, { role: 'assistant', text: res.data.answer }])
    } catch {
      setMessages((prev) => [
        ...prev,
        { role: 'assistant', text: 'Server se connect nahi ho pa raha. Backend check karo.' },
      ])
    } finally {
      setLoading(false)
    }
  }

  const handleKeyDown = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      sendMessage()
    }
  }

  return (
    <>
      {open && (
        <div className="fixed bottom-24 right-4 z-[60] w-[min(92vw,380px)] overflow-hidden rounded-2xl border border-slate-200 bg-white shadow-2xl md:right-6">
          <div className="flex items-center justify-between bg-gradient-to-r from-indigo-600 to-cyan-500 px-4 py-3 text-white">
            <div>
              <p className="text-sm font-bold">Scheme Assistant</p>
              <p className="text-[11px] text-indigo-100">Online</p>
            </div>
            <button
              onClick={() => setOpen(false)}
              className="rounded-md bg-white/20 px-2 py-1 text-xs font-semibold hover:bg-white/30"
            >
              Close
            </button>
          </div>

          <div className="max-h-[52vh] space-y-3 overflow-y-auto bg-slate-50 p-3">
            {messages.map((msg, idx) => (
              <div
                key={idx}
                className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}
              >
                <div
                  className={`max-w-[85%] rounded-2xl px-3 py-2 text-sm leading-relaxed ${
                    msg.role === 'user'
                      ? 'rounded-br-md bg-slate-900 text-white'
                      : 'rounded-bl-md border border-slate-200 bg-white text-slate-800'
                  }`}
                >
                  {msg.text}
                </div>
              </div>
            ))}
            {loading && (
              <div className="flex justify-start">
                <div className="rounded-2xl rounded-bl-md border border-slate-200 bg-white px-3 py-2 text-sm text-slate-500">
                  Typing...
                </div>
              </div>
            )}
            <div ref={bottomRef} />
          </div>

          <div className="border-t border-slate-200 bg-white p-3">
            <div className="flex items-end gap-2">
              <textarea
                value={input}
                onChange={(e) => setInput(e.target.value)}
                onKeyDown={handleKeyDown}
                placeholder="Type a message..."
                rows={1}
                className="max-h-24 flex-1 resize-none rounded-xl border border-slate-200 px-3 py-2 text-sm focus:border-indigo-400 focus:outline-none"
              />
              <button
                onClick={sendMessage}
                disabled={loading || !input.trim()}
                className="rounded-xl bg-gradient-to-r from-indigo-600 to-cyan-500 px-4 py-2 text-sm font-semibold text-white disabled:opacity-50"
              >
                Send
              </button>
            </div>
          </div>
        </div>
      )}

      <button
        onClick={() => setOpen((prev) => !prev)}
        className="fixed bottom-4 right-4 z-[60] rounded-full bg-gradient-to-r from-indigo-600 to-cyan-500 px-5 py-3 text-sm font-bold text-white shadow-xl transition hover:-translate-y-0.5 md:bottom-6 md:right-6"
      >
        {open ? 'Minimize Chat' : 'Chat with us'}
      </button>
    </>
  )
}

export default ChatWidget
