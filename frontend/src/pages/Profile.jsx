import { useState, useEffect } from 'react'
import axios from 'axios'

function Profile() {
  const [profile, setProfile] = useState({
    name: '',
    age: 25,
    occupation: 'farmer',
    category: 'general',
    state: 'all',
    income: 200000
  })
  const [eligibleSchemes, setEligibleSchemes] = useState([])
  const [loading, setLoading] = useState(false)
  const [saved, setSaved] = useState(false)

  useEffect(() => {
    const savedData = localStorage.getItem('userProfile')
    if (savedData) setProfile(JSON.parse(savedData))
  }, [])

  const saveProfile = () => {
    localStorage.setItem('userProfile', JSON.stringify(profile))
    setSaved(true)
    setTimeout(() => setSaved(false), 2000)
  }

  const findSchemes = async () => {
    setLoading(true)
    try {
      const res = await axios.post('http://127.0.0.1:8000/api/eligible', {
        user_profile: profile
      })
      setEligibleSchemes(res.data.eligible_schemes)
    } catch (err) {
      console.error(err)
    }
    setLoading(false)
  }

  const getIncomeText = (scheme) => {
    if (scheme.eligibility.income_max) {
      return 'Rs ' + scheme.eligibility.income_max.toLocaleString()
    }
    return 'Koi limit nahi'
  }

  return (
    <div className="mx-auto max-w-5xl px-4 py-8 md:px-6 md:py-10">
      <div className="mb-8 rounded-3xl border border-slate-200 bg-white/80 p-6 shadow-sm backdrop-blur">
        <p className="mb-2 inline-block rounded-full bg-cyan-50 px-3 py-1 text-xs font-semibold text-cyan-700">
          Premium Profile
        </p>
        <h1 className="mb-2 text-3xl font-black text-slate-900">Smart Eligibility Profile</h1>
        <p className="text-slate-600">Profile save karo aur one-click me relevant schemes nikalo.</p>
      </div>

      <div className="grid grid-cols-1 gap-8 md:grid-cols-[1.1fr_1fr]">

        <div className="rounded-3xl border border-slate-200 bg-gradient-to-b from-white to-slate-50 p-6 shadow-sm">
          <h2 className="font-bold text-gray-800 text-lg mb-5">Aapki Jankari</h2>
          <div className="space-y-4">

            <div>
              <label className="text-xs font-medium text-gray-500 uppercase tracking-wide">Aapka Naam</label>
              <input
                type="text"
                value={profile.name}
                onChange={e => setProfile({...profile, name: e.target.value})}
                placeholder="Naam likho..."
                className="mt-1 w-full rounded-xl border border-gray-200 px-4 py-2 text-sm focus:border-blue-400 focus:outline-none"
              />
            </div>

            <div>
              <label className="text-xs font-medium text-gray-500 uppercase tracking-wide">Umar</label>
              <input
                type="number"
                value={profile.age}
                onChange={e => setProfile({...profile, age: parseInt(e.target.value)})}
                className="mt-1 w-full rounded-xl border border-gray-200 px-4 py-2 text-sm focus:border-blue-400 focus:outline-none"
              />
            </div>

            <div>
              <label className="text-xs font-medium text-gray-500 uppercase tracking-wide">Peshaa</label>
              <select
                value={profile.occupation}
                onChange={e => setProfile({...profile, occupation: e.target.value})}
                className="mt-1 w-full rounded-xl border border-gray-200 px-4 py-2 text-sm focus:border-blue-400 focus:outline-none"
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
                className="mt-1 w-full rounded-xl border border-gray-200 px-4 py-2 text-sm focus:border-blue-400 focus:outline-none"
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
                className="mt-1 w-full rounded-xl border border-gray-200 px-4 py-2 text-sm focus:border-blue-400 focus:outline-none"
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
                step="10000"
                className="mt-1 w-full rounded-xl border border-gray-200 px-4 py-2 text-sm focus:border-blue-400 focus:outline-none"
              />
            </div>
          </div>

          <div className="mt-6 flex gap-3">
            <button
              onClick={saveProfile}
              className="flex-1 rounded-xl bg-slate-900 py-2.5 text-sm font-semibold text-white transition-colors hover:bg-slate-800"
            >
              {saved ? 'Saved!' : 'Save Karo'}
            </button>
            <button
              onClick={findSchemes}
              disabled={loading}
              className="flex-1 rounded-xl bg-gradient-to-r from-indigo-600 to-cyan-500 py-2.5 text-sm font-semibold text-white transition hover:opacity-95 disabled:opacity-50"
            >
              {loading ? 'Dhundh raha hoon...' : 'Schemes Dhundo'}
            </button>
          </div>
        </div>

        <div>
          <h2 className="mb-5 text-lg font-bold text-gray-800">
            Eligible Schemes
            {eligibleSchemes.length > 0 && (
              <span className="ml-2 rounded-full bg-emerald-100 px-2 py-1 text-xs font-normal text-emerald-700">
                {eligibleSchemes.length} schemes
              </span>
            )}
          </h2>

          {eligibleSchemes.length === 0 && !loading && (
            <div className="rounded-2xl border border-slate-200 bg-white p-8 text-center shadow-sm">
              <div className="text-4xl mb-3">🔍</div>
              <p className="text-gray-500 text-sm">Profile fill karo aur Schemes Dhundo button dabao</p>
            </div>
          )}

          <div className="space-y-4">
            {eligibleSchemes.map((scheme, i) => (
              <div key={i} className="rounded-3xl border border-slate-200 bg-gradient-to-b from-white to-slate-50 p-5 shadow-sm">
                <div className="flex justify-between items-start mb-2">
                  <h3 className="font-bold text-gray-800 text-sm">{scheme.name}</h3>
                  <span className="bg-green-100 text-green-700 text-xs px-2 py-1 rounded-full">Eligible</span>
                </div>
                <p className="text-green-600 text-xs font-medium mb-2">{scheme.benefits}</p>
                <p className="text-gray-500 text-xs mb-2">Income limit: {getIncomeText(scheme)}</p>
                <div className="flex flex-wrap gap-1 mb-3">
  {scheme.documents.slice(0, 2).map((doc, j) => (
    <span
      key={j}
      className="bg-amber-50 text-amber-700 text-xs px-2 py-1 rounded-full"
    >
      {doc}
    </span>
  ))}
</div>

<a
  href={scheme.apply_url}
  target="_blank"
  rel="noopener noreferrer"
  className="text-indigo-600 text-xs font-semibold hover:underline"
>
  Apply Karein
</a>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  )
}
export default Profile
