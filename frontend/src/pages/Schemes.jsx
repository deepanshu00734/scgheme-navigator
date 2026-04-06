import { useState, useEffect } from 'react'
import axios from 'axios'

function Schemes() {
  const [schemes, setSchemes] = useState([])
  const [filtered, setFiltered] = useState([])
  const [loading, setLoading] = useState(true)
  const [search, setSearch] = useState('')
  const [stateFilter, setStateFilter] = useState('all')
  const [selected, setSelected] = useState(null)

  useEffect(() => {
    axios.get('http://127.0.0.1:8000/api/schemes')
      .then(res => {
        setSchemes(res.data.schemes)
        setFiltered(res.data.schemes)
        setLoading(false)
      })
      .catch(() => setLoading(false))
  }, [])

  useEffect(() => {
    let result = schemes
    if (search) {
      result = result.filter(s =>
        s.name.toLowerCase().includes(search.toLowerCase()) ||
        s.benefits.toLowerCase().includes(search.toLowerCase())
      )
    }
    if (stateFilter !== 'all') {
      result = result.filter(s => s.state === stateFilter || s.state === 'all')
    }
    setFiltered(result)
  }, [search, stateFilter, schemes])

  if (selected) {
    return (
      <div className="mx-auto max-w-3xl px-4 py-8 md:px-6 md:py-10">
        <button
          onClick={() => setSelected(null)}
          className="mb-6 flex items-center gap-1 text-sm font-medium text-indigo-600 hover:underline"
        >
          ← Back to list
        </button>
        <div className="rounded-3xl border border-slate-200 bg-white p-6 shadow-sm md:p-8">
          <div className="flex items-start justify-between mb-6">
            <div>
              <h1 className="text-2xl font-black text-slate-900">{selected.name}</h1>
              <p className="mt-1 text-sm text-indigo-600">{selected.ministry}</p>
            </div>
            <span className="rounded-full bg-slate-900 px-3 py-1 text-xs font-medium text-white">
              {selected.state === 'all' ? 'Sabhi States' : selected.state}
            </span>
          </div>
          <div className="space-y-5">
            <div className="rounded-xl bg-gradient-to-r from-indigo-50 to-cyan-50 p-4">
              <h3 className="mb-2 font-bold text-indigo-900">Benefits</h3>
              <p className="text-sm text-indigo-800">{selected.benefits}</p>
            </div>
            <div className="rounded-xl bg-slate-50 p-4">
              <h3 className="mb-3 font-bold text-slate-800">Eligibility</h3>
              <div className="grid grid-cols-2 gap-3 text-sm">
                <div>
                  <span className="text-gray-500">Umar: </span>
                  <span className="font-medium">{selected.eligibility.min_age} - {selected.eligibility.max_age} saal</span>
                </div>
                <div>
                  <span className="text-gray-500">Peshaa: </span>
                  <span className="font-medium">{selected.eligibility.occupation.join(', ')}</span>
                </div>
                <div>
                  <span className="text-gray-500">Category: </span>
                  <span className="font-medium">{selected.eligibility.category.join(', ').toUpperCase()}</span>
                </div>
                <div>
                  <span className="text-gray-500">Income: </span>
                  <span className="font-medium">
                    {selected.eligibility.income_max ? 'Rs ' + selected.eligibility.income_max.toLocaleString() : 'Koi limit nahi'}
                  </span>
                </div>
              </div>
            </div>
            <div className="rounded-xl bg-amber-50 p-4">
              <h3 className="mb-2 font-bold text-amber-800">Zaroori Documents</h3>
              <ul className="space-y-1">
                {selected.documents.map((doc, i) => (
                  <li key={i} className="text-amber-700 text-sm">• {doc}</li>
                ))}
              </ul>
            </div>
            <a
  href={selected.apply_url}
  target="_blank"
  rel="noopener noreferrer"
  className="block rounded-xl bg-gradient-to-r from-indigo-600 to-cyan-500 py-3 text-center font-bold text-white transition hover:opacity-95"
>
  Apply Karein
</a>
          </div>
        </div>
      </div>
    )
  }

  return (
    <div className="mx-auto max-w-5xl px-4 py-8 md:px-6 md:py-10">
      <div className="mb-8 rounded-3xl border border-slate-200 bg-white/80 p-6 shadow-sm backdrop-blur">
        <p className="mb-2 inline-block rounded-full bg-indigo-50 px-3 py-1 text-xs font-semibold text-indigo-700">
          Premium Explorer
        </p>
        <h1 className="mb-2 text-3xl font-black text-slate-900">Explore Schemes</h1>
        <p className="text-slate-600">Search, filter, compare and open details fast.</p>
      </div>
      <div className="mb-8 flex flex-wrap gap-4 rounded-2xl border border-slate-200 bg-white p-4 shadow-sm">
        <input
          type="text"
          placeholder="Search by scheme name or benefits..."
          value={search}
          onChange={e => setSearch(e.target.value)}
          className="min-w-48 flex-1 rounded-xl border border-gray-200 px-4 py-2 text-sm focus:border-blue-400 focus:outline-none"
        />
        <select
          value={stateFilter}
          onChange={e => setStateFilter(e.target.value)}
          className="rounded-xl border border-gray-200 px-4 py-2 text-sm focus:border-blue-400 focus:outline-none"
        >
          <option value="all">All States</option>
          <option value="Madhya Pradesh">Madhya Pradesh</option>
          <option value="Maharashtra">Maharashtra</option>
          <option value="Uttar Pradesh">Uttar Pradesh</option>
        </select>
      </div>
      {loading ? (
        <div className="text-center py-20 text-gray-400">Loading schemes...</div>
      ) : (
        <div>
          <p className="mb-4 text-sm font-medium text-slate-600">{filtered.length} schemes found</p>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
            {filtered.map((scheme, i) => (
              <div
                key={i}
                className="group cursor-pointer rounded-3xl border border-slate-200 bg-gradient-to-b from-white to-slate-50 p-5 shadow-sm transition-all hover:-translate-y-1 hover:border-indigo-200 hover:shadow-xl"
                onClick={() => setSelected(scheme)}
              >
                <div className="flex justify-between items-start mb-3">
                  <h3 className="font-bold text-gray-800 text-base leading-tight">{scheme.name}</h3>
                  <span className="ml-2 flex-shrink-0 rounded-full bg-slate-900 px-2 py-1 text-xs text-white">
                    {scheme.state === 'all' ? 'All India' : scheme.state}
                  </span>
                </div>
                <p className="mb-3 line-clamp-2 text-sm font-medium text-emerald-700">{scheme.benefits}</p>
                <p className="text-xs text-slate-500">{scheme.ministry}</p>
                <div className="mt-4 flex items-center justify-between">
                  <div className="flex gap-1 flex-wrap">
                    {scheme.eligibility.occupation.slice(0,2).map((o, j) => (
                      <span key={j} className="rounded-full bg-slate-100 px-2 py-1 text-xs text-slate-700">{o}</span>
                    ))}
                  </div>
                  <span className="text-xs font-semibold text-indigo-600 group-hover:underline">View details</span>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  )
}

export default Schemes