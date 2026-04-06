import { useState, useRef, useEffect } from 'react'
import axios from 'axios'

function Chat() {
  const [messages, setMessages] = useState([
    {
      role: 'assistant',
      text: 'Namaste! 🙏 Main aapko sarkari yojanaon ke baare mein bataunga. Hindi ya English mein poochh sakte hain!'
    }
  ])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)
  const [profile, setProfile] = useState({
    name: 'Ramesh',
    age: 30,
    occupation: 'farmer',
    category: 'general',
    state: 'all',
    income: 200000
  })
  const bottomRef = useRef(null)

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages])

  const sendMessage = async () => {
    if (!input.trim() || loading) return

    const userMsg = { role: 'user', text: input }
    setMessages(prev => [...prev, userMsg])
    setInput('')
    setLoading(true)

    try {
      const res = await axios.post('http://127.0.0.1:8000/api/chat', {
        question: input,
        user_profile: profile
      })
      setMessages(prev => [...prev, {
        role: 'assistant',
        text: res.data.answer
      }])
    } catch (err) {
      setMessages(prev => [...prev, {
        role: 'assistant',
        text: '❌ Server se connect nahi ho pa raha. Backend chal raha hai?'
      }])
    }
    setLoading(false)
  }

  const handleKey = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      sendMessage()
    }
  }

  return (
    <div className="mx-auto grid h-[calc(100vh-78px)] w-full max-w-7xl gap-4 px-4 pb-4 pt-3 md:grid-cols-[320px_1fr] md:px-6 md:pb-6">
      <aside className="overflow-y-auto rounded-3xl border border-slate-200 bg-gradient-to-b from-white to-slate-50 p-5 shadow-sm">
        <h2 className="text-lg font-black text-slate-900">Profile Context</h2>
        <p className="mb-5 mt-1 text-xs text-slate-500">Ye details better recommendations ke liye use hoti hain.</p>

        <div className="space-y-4">
          <div>
            <label className="text-xs font-medium text-gray-500 uppercase tracking-wide">Naam</label>
            <input
              type="text"
              value={profile.name}
              onChange={e => setProfile({...profile, name: e.target.value})}
              className="mt-1 w-full rounded-xl border border-slate-200 bg-white px-3 py-2 text-sm focus:border-indigo-400 focus:outline-none"
            />
          </div>

          <div>
            <label className="text-xs font-medium text-gray-500 uppercase tracking-wide">Umar</label>
            <input
              type="number"
              value={profile.age}
              onChange={e => setProfile({...profile, age: parseInt(e.target.value)})}
              className="mt-1 w-full rounded-xl border border-slate-200 bg-white px-3 py-2 text-sm focus:border-indigo-400 focus:outline-none"
            />
          </div>

          <div>
            <label className="text-xs font-medium text-gray-500 uppercase tracking-wide">Peshaa</label>
            <select
              value={profile.occupation}
              onChange={e => setProfile({...profile, occupation: e.target.value})}
              className="mt-1 w-full rounded-xl border border-slate-200 bg-white px-3 py-2 text-sm focus:border-indigo-400 focus:outline-none"
            >
              <option value="farmer">Kisan</option>
              <option value="student">Student</option>
              <option value="small business">Chhota Vyapaar</option>
              <option value="any">Koi bhi</option>
            </select>
          </div>

          <div>
            <label className="text-xs font-medium text-gray-500 uppercase tracking-wide">Category</label>
            <select
              value={profile.category}
              onChange={e => setProfile({...profile, category: e.target.value})}
              className="mt-1 w-full rounded-xl border border-slate-200 bg-white px-3 py-2 text-sm focus:border-indigo-400 focus:outline-none"
            >
              <option value="general">General</option>
              <option value="sc">SC</option>
              <option value="st">ST</option>
              <option value="obc">OBC</option>
            </select>
          </div>

          <div>
            <label className="text-xs font-medium text-gray-500 uppercase tracking-wide">State</label>
            <select
              value={profile.state}
              onChange={e => setProfile({...profile, state: e.target.value})}
              className="mt-1 w-full rounded-xl border border-slate-200 bg-white px-3 py-2 text-sm focus:border-indigo-400 focus:outline-none"
            >
              <option value="all">Sabhi States</option>
              <option value="Madhya Pradesh">Madhya Pradesh</option>
              <option value="Maharashtra">Maharashtra</option>
              <option value="Uttar Pradesh">Uttar Pradesh</option>
            </select>
          </div>

          <div>
            <label className="text-xs font-medium text-gray-500 uppercase tracking-wide">Salana Aay (Rs)</label>
            <input
              type="number"
              value={profile.income}
              onChange={e => setProfile({...profile, income: parseInt(e.target.value)})}
              className="mt-1 w-full rounded-xl border border-slate-200 bg-white px-3 py-2 text-sm focus:border-indigo-400 focus:outline-none"
              step="10000"
            />
          </div>
        </div>

        <div className="mt-6 rounded-xl border border-cyan-100 bg-cyan-50 p-3">
          <p className="text-xs text-cyan-700">Tip: profile jitna accurate hoga, suggestions utni useful hongi.</p>
        </div>
      </aside>

      <section className="flex min-h-0 flex-col overflow-hidden rounded-3xl border border-slate-200 bg-white shadow-sm">
        <div className="flex-1 space-y-4 overflow-y-auto bg-gradient-to-b from-slate-50 via-white to-slate-50 p-4 md:p-6">
          {messages.map((msg, i) => (
            <div key={i} className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}>
              {msg.role === 'assistant' && (
                <div className="mr-3 mt-1 flex h-8 w-8 flex-shrink-0 items-center justify-center rounded-full bg-gradient-to-r from-indigo-600 to-cyan-500 text-sm text-white">
                  🤖
                </div>
              )}
              <div className={`max-w-xl rounded-2xl px-4 py-3 text-sm leading-relaxed ${
                msg.role === 'user'
                  ? 'rounded-tr-none bg-gradient-to-r from-slate-900 to-slate-800 text-white'
                  : 'rounded-tl-none border border-slate-200 bg-white text-slate-800 shadow-sm'
              }`}>
                {msg.text}
              </div>
              {msg.role === 'user' && (
                <div className="ml-3 mt-1 flex h-8 w-8 flex-shrink-0 items-center justify-center rounded-full bg-slate-200 text-sm">
                  👤
                </div>
              )}
            </div>
          ))}

          {loading && (
            <div className="flex justify-start">
              <div className="mr-3 flex h-8 w-8 flex-shrink-0 items-center justify-center rounded-full bg-gradient-to-r from-indigo-600 to-cyan-500 text-sm text-white">
                🤖
              </div>
              <div className="rounded-2xl rounded-tl-none border border-slate-200 bg-white px-4 py-3 shadow-sm">
                <div className="flex gap-1 items-center">
                  <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{animationDelay:'0ms'}}></div>
                  <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{animationDelay:'150ms'}}></div>
                  <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{animationDelay:'300ms'}}></div>
                </div>
              </div>
            </div>
          )}
          <div ref={bottomRef} />
        </div>

        <div className="border-t border-slate-200 bg-white p-4">
          <div className="flex gap-3 items-end">
            <textarea
              value={input}
              onChange={e => setInput(e.target.value)}
              onKeyDown={handleKey}
              placeholder="Hindi ya English mein likho... (Enter = bhejo)"
              rows={1}
              className="max-h-28 flex-1 resize-none rounded-xl border border-slate-200 px-4 py-3 text-sm focus:border-indigo-400 focus:outline-none"
            />
            <button
              onClick={sendMessage}
              disabled={loading || !input.trim()}
              className="rounded-xl bg-gradient-to-r from-indigo-600 to-cyan-500 px-5 py-3 text-sm font-semibold text-white transition hover:opacity-95 disabled:cursor-not-allowed disabled:opacity-50"
            >
              Send
            </button>
          </div>
          <p className="mt-2 text-center text-xs text-slate-400">
            Hindi mein bhi poochh sakte hain — जैसे "किसानों के लिए योजना बताओ"
          </p>
        </div>
      </section>
    </div>
  )
}

export default Chat
