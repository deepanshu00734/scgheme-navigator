import { useState } from 'react'
import { Link, useLocation } from 'react-router-dom'

function Navbar() {
  const location = useLocation()
  const [open, setOpen] = useState(false)

  const links = [
    { path: '/', label: 'Home' },
    { path: '/chat', label: 'Chat' },
    { path: '/schemes', label: 'Schemes' },
    { path: '/profile', label: 'Profile' },
  ]

  return (
    <nav className="sticky top-0 z-50 border-b border-slate-200/70 bg-white/80 px-4 py-3 backdrop-blur-xl md:px-6">
      <div className="mx-auto flex w-full max-w-6xl items-center justify-between gap-3">
        <Link to="/" className="flex items-center gap-2">
          <span className="text-2xl">🇮🇳</span>
          <span className="bg-gradient-to-r from-indigo-700 to-cyan-600 bg-clip-text text-lg font-black tracking-tight text-transparent md:text-xl">
            Scheme Navigator
          </span>
        </Link>

        <button
          className="rounded-lg border border-slate-200 bg-white px-3 py-1.5 text-sm font-medium text-slate-700 md:hidden"
          onClick={() => setOpen((prev) => !prev)}
        >
          Menu
        </button>

        <div className="hidden items-center gap-2 rounded-full border border-slate-200 bg-white p-1 shadow-sm md:flex">
          {links.map((link) => (
            <Link
              key={link.path}
              to={link.path}
              className={`rounded-full px-3 py-1.5 text-sm font-semibold transition md:px-4 ${
                location.pathname === link.path
                  ? 'bg-gradient-to-r from-indigo-600 to-cyan-500 text-white shadow'
                  : 'text-slate-600 hover:bg-slate-100 hover:text-slate-900'
              }`}
            >
              {link.label}
            </Link>
          ))}
        </div>
      </div>

      {open && (
        <div className="mx-auto mt-3 grid w-full max-w-6xl gap-2 rounded-2xl border border-slate-200 bg-white p-3 md:hidden">
          {links.map((link) => (
            <Link
              key={link.path}
              to={link.path}
              onClick={() => setOpen(false)}
              className={`rounded-xl px-3 py-2 text-sm font-semibold ${
                location.pathname === link.path
                  ? 'bg-gradient-to-r from-indigo-600 to-cyan-500 text-white'
                  : 'bg-slate-50 text-slate-700'
              }`}
            >
              {link.label}
            </Link>
          ))}
        </div>
      )}
    </nav>
  )
}

export default Navbar