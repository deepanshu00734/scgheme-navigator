import { Link } from 'react-router-dom'

function Landing() {
  const features = [
    { icon: '⚡', title: 'Instant Discovery', desc: 'User query se seconds me relevant schemes.' },
    { icon: '🧠', title: 'AI Assistance', desc: 'Chat style explanation with benefits and docs.' },
    { icon: '🎯', title: 'Eligibility Focus', desc: 'Profile based filtering for better accuracy.' },
    { icon: '🔗', title: 'Apply Faster', desc: 'Direct links and required documents together.' },
  ]

  const stats = [
    { num: '10+', label: 'Schemes' },
    { num: '2', label: 'Languages' },
    { num: '24x7', label: 'Available' },
    { num: '0', label: 'Signup Needed' },
  ]

  return (
    <div className="min-h-screen text-slate-900">
      <section className="relative overflow-hidden px-6 pb-16 pt-14 md:pb-20 md:pt-20">
        <div className="pointer-events-none absolute inset-0 -z-10 bg-[radial-gradient(circle_at_90%_10%,_#22d3ee26,_transparent_40%),radial-gradient(circle_at_10%_40%,_#6366f128,_transparent_42%)]" />
        <div className="mx-auto grid max-w-6xl gap-8 md:grid-cols-[1.2fr_1fr] md:items-center">
          <div>
            <div className="mb-5 inline-flex items-center gap-2 rounded-full border border-indigo-100 bg-white px-4 py-2 text-xs font-semibold text-indigo-700 shadow-sm">
              <span className="h-2 w-2 rounded-full bg-emerald-500" />
              Smart Government Scheme Finder
            </div>
            <h1 className="mb-5 text-4xl font-black leading-tight tracking-tight md:text-6xl">
              Better UI, faster results.
              <span className="block bg-gradient-to-r from-indigo-700 to-cyan-600 bg-clip-text text-transparent">
                Scheme discovery made modern.
              </span>
            </h1>
            <p className="mb-8 max-w-xl text-slate-600 md:text-lg">
              Hindi ya English me sawal poocho, AI se concise answer pao, aur direct scheme details ek hi flow me dekho.
            </p>
            <div className="flex flex-wrap gap-3">
              <Link
                to="/chat"
                className="rounded-xl bg-gradient-to-r from-indigo-600 to-cyan-500 px-7 py-3 font-bold text-white shadow-lg shadow-cyan-100 transition hover:-translate-y-0.5"
              >
                Start Chat
              </Link>
              <Link
                to="/schemes"
                className="rounded-xl border border-slate-200 bg-white px-7 py-3 font-bold text-slate-800 transition hover:border-slate-300"
              >
                Explore Schemes
              </Link>
            </div>
          </div>

          <div className="rounded-3xl border border-slate-200 bg-white/90 p-5 shadow-2xl shadow-indigo-100 backdrop-blur">
            <p className="mb-4 text-sm font-semibold text-slate-700">Trending categories</p>
            <div className="mb-6 flex flex-wrap gap-2">
              {['Farmer', 'Student', 'Women', 'Health', 'Startup', 'Housing'].map((tag) => (
                <span key={tag} className="rounded-full border border-slate-200 bg-slate-50 px-3 py-1 text-xs text-slate-700">
                  {tag}
                </span>
              ))}
            </div>
            <div className="space-y-3">
              <div className="rounded-xl border border-slate-200 bg-white p-4">
                <p className="text-xs font-semibold text-cyan-700">Suggested</p>
                <p className="mt-1 font-semibold text-slate-900">PM Kisan Samman Nidhi</p>
                <p className="mt-1 text-sm text-slate-500">Direct income support for small farmers.</p>
              </div>
              <div className="rounded-xl border border-slate-200 bg-white p-4">
                <p className="text-xs font-semibold text-indigo-600">Suggested</p>
                <p className="mt-1 font-semibold text-slate-900">Ayushman Bharat Yojana</p>
                <p className="mt-1 text-sm text-slate-500">Health coverage for eligible families.</p>
              </div>
            </div>
          </div>
        </div>
      </section>

      <section className="px-6">
        <div className="mx-auto grid max-w-5xl grid-cols-2 gap-4 rounded-2xl border border-slate-200 bg-white p-5 text-center shadow-sm md:grid-cols-4 md:gap-6 md:p-6">
          {stats.map((s, i) => (
            <div key={i}>
              <div className="text-3xl font-black text-indigo-700">{s.num}</div>
              <div className="mt-1 text-sm text-slate-500">{s.label}</div>
            </div>
          ))}
        </div>
      </section>

      <section className="px-6 py-20">
        <div className="mx-auto max-w-5xl">
          <h2 className="mb-4 text-center text-3xl font-bold text-slate-900">Why this feels better</h2>
          <p className="mb-12 text-center text-slate-500">Designed for clarity, speed, and confidence.</p>
          <div className="grid grid-cols-1 gap-6 md:grid-cols-2">
            {features.map((f, i) => (
              <div
                key={i}
                className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm transition-all hover:-translate-y-0.5 hover:border-indigo-200"
              >
                <div className="text-4xl mb-4">{f.icon}</div>
                <h3 className="mb-2 text-lg font-bold text-slate-900">{f.title}</h3>
                <p className="text-slate-600">{f.desc}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      <section className="px-6 pb-20 text-center">
        <div className="mx-auto max-w-3xl rounded-3xl border border-slate-200 bg-white p-10 shadow-sm">
          <h2 className="mb-4 text-3xl font-bold">Ready to find your scheme?</h2>
          <p className="mb-8 text-slate-600">
            Start chat, set your profile, and get useful results in minutes.
          </p>
          <Link
            to="/chat"
            className="inline-block rounded-xl bg-gradient-to-r from-indigo-600 to-cyan-500 px-10 py-4 text-lg font-bold text-white transition-all hover:-translate-y-0.5"
          >
            Open AI Chat
          </Link>
        </div>
      </section>

    </div>
  )
}

export default Landing