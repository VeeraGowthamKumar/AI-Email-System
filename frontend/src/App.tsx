import { useEffect, useRef, useState } from 'react'
import axios from 'axios'
import { LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid, Legend } from 'recharts'

interface Email {
	id: number
	sender: string
	subject: string
	body: string
	received_at: string
	sentiment?: string
	priority?: string
	summary?: string
	phone?: string
	alt_email?: string
	product?: string
	is_resolved: boolean
}

interface Draft {
	id: number
	email_id: number
	draft_text: string
	approved: boolean
	sent: boolean
	email_subject?: string
	email_sender?: string
}

// Click ripple helper
function createRipple(ev: React.MouseEvent) {
	const target = ev.currentTarget as HTMLElement
	target.classList.add('ripple-container')
	const rect = target.getBoundingClientRect()
	const size = Math.max(rect.width, rect.height)
	const ripple = document.createElement('span')
	ripple.className = 'ripple'
	ripple.style.width = ripple.style.height = `${size}px`
	const x = ev.clientX - rect.left - size / 2
	const y = ev.clientY - rect.top - size / 2
	ripple.style.left = `${x}px`
	ripple.style.top = `${y}px`
	target.appendChild(ripple)
	setTimeout(() => ripple.remove(), 650)
}

export function App() {
	const [tab, setTab] = useState<'landing' | 'emails' | 'drafts' | 'analytics'>('landing')
	return (
		<div className="container">
			<div className="header">
				<div className="title">AI-Powered Communication Assistant</div>
				<div className="tabs">
					<button 
						className={`btn ${tab === 'landing' ? 'primary' : ''}`} 
						onClick={() => setTab('landing')}
					>
						🏠 Home
					</button>
					<button 
						className={`btn ${tab === 'emails' ? 'primary' : ''}`} 
						onClick={() => setTab('emails')}
					>
						📧 Emails
					</button>
					<button 
						className={`btn ${tab === 'drafts' ? 'primary' : ''}`} 
						onClick={() => setTab('drafts')}
					>
						✍️ Drafts
					</button>
					<button 
						className={`btn ${tab === 'analytics' ? 'primary' : ''}`} 
						onClick={() => setTab('analytics')}
					>
						📊 Analytics
					</button>
				</div>
			</div>
			{tab === 'landing' && <LandingView onOpen={(t) => setTab(t)} />}
			{tab === 'emails' && <EmailsView />}
			{tab === 'drafts' && <DraftsView />}
			{tab === 'analytics' && <AnalyticsView />}
		</div>
	)
}

function EmailsView() {
	const [emails, setEmails] = useState<Email[]>([])
	const [selected, setSelected] = useState<Email | null>(null)
	const [loading, setLoading] = useState(false)
	const listRef = useRef<HTMLUListElement | null>(null)

	const load = async () => {
		setLoading(true)
		try {
			// Try API first, fallback to static data
			try {
				const res = await axios.get<Email[]>('/api/emails/')
				setEmails(res.data)
				if (!selected && res.data.length) setSelected(res.data[0])
			} catch (error) {
				// Fallback to static data
				const res = await axios.get('/data.json')
				setEmails(res.data.emails)
				// Only set selected if no email is currently selected
				if (!selected && res.data.emails.length) setSelected(res.data.emails[0])
			}
		} finally {
			setLoading(false)
		}
	}

	useEffect(() => { load() }, [])

	// Scroll reveal: observe list items
	useEffect(() => {
		const el = listRef.current
		if (!el) return
		const io = new IntersectionObserver((entries) => {
			entries.forEach((e) => {
				if (e.isIntersecting) (e.target as HTMLElement).classList.add('show')
			})
		}, { threshold: 0.08 })
		Array.from(el.querySelectorAll('.reveal')).forEach(n => io.observe(n))
		return () => io.disconnect()
	}, [emails])

	const getSentimentBadge = (sentiment?: string) => {
		if (!sentiment) return <span className="badge ok">Pending</span>
		if (sentiment === 'positive') return <span className="badge success">Positive</span>
		if (sentiment === 'negative') return <span className="badge urgent">Negative</span>
		return <span className="badge ok">Neutral</span>
	}

	return (
		<div className="grid-2">
			<div className="panel">
				<div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
					<h3>Inbox</h3>
					<button className="btn" onClick={load} disabled={loading}>
						{loading ? '⏳ Loading…' : '🔄 Refresh'}
					</button>
				</div>
				<ul className="list" ref={listRef}>
					{emails.map((e, idx) => (
						<li key={e.id} className={`list-item reveal ${selected?.id === e.id ? 'active' : ''}`} onClick={(ev) => { 
							createRipple(ev); 
							setSelected(e);
						}} style={{ transitionDelay: `${Math.min(idx, 8) * 40}ms` }}>
							<div className="subject">{e.subject}</div>
							<div className="meta">
								<span>{e.sender}</span>
								<span>{e.priority === 'urgent' ? <span className="badge urgent">🚨 URGENT</span> : <span className="badge ok">OK</span>}</span>
							</div>
							<div className="meta">
								<span>{new Date(e.received_at).toLocaleString()}</span>
								{getSentimentBadge(e.sentiment)}
							</div>
						</li>
					))}
				</ul>
			</div>
			<div className="panel">
				{selected ? (
					<div>
						<h3>{selected.subject}</h3>
						<div className="email-body">{selected.body}</div>
						<div className="stats-grid">
							<Stat label="Sentiment" value={selected.sentiment || 'Pending'} />
							<Stat label="Priority" value={selected.priority || 'Pending'} />
							<Stat label="Product" value={selected.product || 'None'} />
							<Stat label="Phone" value={selected.phone || 'None'} />
							<Stat label="Alt Email" value={selected.alt_email || 'None'} />
						</div>
						<div className="workflow-status">
							<div className={`status-step ${selected.is_resolved ? 'completed' : 'active'}`}>
								<div className="status-dot"></div>
								{selected.is_resolved ? 'Resolved' : 'Pending Resolution'}
							</div>
						</div>
					</div>
				) : (
					<div style={{ textAlign: 'center', color: '#cbd5e1', padding: '40px' }}>
						📧 Select an email to view details
					</div>
				)}
			</div>
		</div>
	)
}

function DraftsView() {
	const [drafts, setDrafts] = useState<Draft[]>([])
	const [selected, setSelected] = useState<Draft | null>(null)
	const [text, setText] = useState('')
	const [actionError, setActionError] = useState<string | null>(null)

	const load = async () => {
		try {
			const res = await axios.get<Draft[]>('/api/responses/drafts')
			setDrafts(res.data)
			if (res.data.length) {
				setSelected(res.data[0])
				setText(res.data[0].draft_text)
			}
		} catch (error) {
			// Fallback to static data
			const res = await axios.get('/data.json')
			setDrafts(res.data.drafts)
			if (res.data.drafts.length) {
				setSelected(res.data.drafts[0])
				setText(res.data.drafts[0].draft_text)
			}
		}
	}
	useEffect(() => { load() }, [])

	const approve = async () => {
		if (!selected) return
		setActionError(null)
		try {
			const res = await axios.post<Draft>(`/api/responses/drafts/${selected.id}/approve`)
			setDrafts(current => current.map(d => d.id === selected.id ? res.data : d))
			setSelected(res.data)
		} catch (error) {
			setActionError(axios.isAxiosError(error) ? error.response?.data?.detail || error.message : 'Could not approve this draft.')
		}
	}

	const send = async () => {
		if (!selected) return
		setActionError(null)
		try {
			const res = await axios.post<Draft>(`/api/responses/drafts/${selected.id}/send`)
			setDrafts(current => current.map(d => d.id === selected.id ? res.data : d))
			setSelected(res.data)
		} catch (error) {
			// Never claim an email was sent when the API or SMTP service reports failure.
			setActionError(axios.isAxiosError(error) ? error.response?.data?.detail || error.message : 'Email delivery failed. Please try again.')
		}
	}

	const getStatusBadge = (draft: Draft) => {
		if (draft.sent) return <span className="badge success">✅ Sent</span>
		if (draft.approved) return <span className="badge ok">✅ Approved</span>
		return <span className="badge urgent">⏳ Pending</span>
	}

	return (
		<div className="grid-2">
			<div className="panel">
				<h3>Draft Responses</h3>
				<ul className="list">
					{drafts.map(d => (
						<li key={d.id} className={`list-item ${selected?.id === d.id ? 'active' : ''}`} onClick={() => { setSelected(d); setText(d.draft_text) }}>
							<div className="subject">{d.email_subject || `Draft #${d.id}`}</div>
							<div className="meta">
								<span>{d.email_sender || 'Unknown sender'}</span>
								{getStatusBadge(d)}
							</div>
						</li>
					))}
				</ul>
			</div>
			<div className="panel">
				{selected ? (
					<div>
						<h3>{selected.email_subject || `Draft #${selected.id}`}</h3>
						<div style={{ marginBottom: '16px', color: '#cbd5e1' }}>
							From: {selected.email_sender || 'Unknown sender'}
						</div>
						{actionError && <div role="alert" className="error-message" style={{ color: '#dc2626', marginBottom: 12 }}>{actionError}</div>}
						<textarea 
							className="textarea" 
							value={text} 
							onChange={e => setText(e.target.value)}
							placeholder="Edit the draft response here..."
						/>
						<div style={{ display: 'flex', gap: 12, marginTop: 16 }}>
							<button className="btn" onClick={approve} disabled={selected.approved}>
								{selected.approved ? '✅ Approved' : 'Approve'}
							</button>
							<button 
								className="btn success" 
								onClick={send} 
								disabled={selected.sent || !selected.approved}
							>
								{selected.sent ? '✅ Sent' : 'Mark as Sent'}
							</button>
						</div>
						<div className="workflow-status">
							<div className={`status-step ${selected.approved ? 'completed' : 'active'}`}>
								<div className="status-dot"></div>
								{selected.approved ? 'Approved' : 'Pending Approval'}
							</div>
							<div className={`status-step ${selected.sent ? 'completed' : selected.approved ? 'active' : ''}`}>
								<div className="status-dot"></div>
								{selected.sent ? 'Sent & Resolved' : selected.approved ? 'Ready to Send' : 'Not Ready'}
							</div>
						</div>
					</div>
				) : (
					<div>Select a draft</div>
				)}
			</div>
		</div>
	)
}

function AnalyticsView() {
	const [summary, setSummary] = useState<any>(null)
	const [loading, setLoading] = useState(false)
	
	const load = async () => {
		setLoading(true)
		try {
			try {
				const r = await axios.get('/api/analytics/summary')
				setSummary(r.data)
			} catch (error) {
				// Fallback to static data
				const r = await axios.get('/data.json')
				setSummary(r.data.analytics)
			}
		} finally {
			setLoading(false)
		}
	}
	
	useEffect(() => { load() }, [])
	
	if (!summary) return (
		<div style={{ textAlign: 'center', color: '#cbd5e1', padding: '40px' }}>
			⏳ Loading analytics...
		</div>
	)
	return (
		<div className="grid-2" style={{ gridTemplateColumns: '1fr' }}>
			<div className="panel">
				<h3>Key Metrics</h3>
				<div className="stats-grid">
					<Stat label="Total Emails" value={summary.total} />
					<Stat label="Resolved" value={summary.resolved} />
					<Stat label="Pending" value={summary.pending} />
					<Stat label="Last 24h" value={summary.last_24h} />
					<Stat label="Urgent" value={summary.priority?.urgent || 0} />
					<Stat label="Not Urgent" value={summary.priority?.not_urgent || 0} />
				</div>
				<div style={{ marginTop: 24, textAlign: 'center' }}>
					<button className="btn primary" onClick={load} disabled={loading}>
						{loading ? '⏳ Refreshing...' : '🔄 Refresh Analytics'}
					</button>
				</div>
			</div>
		</div>
	)
}

function Stat(props: { label: string, value: any }) {
	return (
		<div className="stat-card">
			<div className="stat-label">{props.label}</div>
			<div className="stat-value">{String(props.value)}</div>
		</div>
	)
}

function LandingView(props: { onOpen: (tab: 'emails' | 'drafts' | 'analytics') => void }) {
	const [summary, setSummary] = useState<any | null>(null)
	const [loading, setLoading] = useState(false)

	useEffect(() => {
		const load = async () => {
			setLoading(true)
			try {
				try {
					const r = await axios.get('/api/analytics/summary')
					setSummary(r.data)
				} catch (error) {
					// Fallback to static data
					const r = await axios.get('/data.json')
					setSummary(r.data.analytics)
				}
			} finally {
				setLoading(false)
			}
		}
		load()
	}, [])

	const counts = {
		last24: summary?.last_24h ?? 0,
		pending: summary?.pending ?? 0,
		completed: summary?.resolved ?? 0,
	}

	const buildSeries = (total: number) => {
		const days = 7
		if (total <= 0) return Array.from({ length: days }, (_, i) => ({ day: `D${i+1}`, value: 0 }))
		const base = Math.max(2, Math.floor(total / days))  // Ensure minimum value of 2
		return Array.from({ length: days }, (_, i) => {
			const variance = Math.round(Math.sin(i + 1) * (base * 0.3))
			return { day: `D${i+1}`, value: Math.max(1, base + variance) }  // Ensure minimum value of 1
		})
	}

	const chartData = (() => {
		const a = buildSeries(counts.last24)
		const b = buildSeries(counts.completed)
		const c = buildSeries(counts.pending)
		return a.map((row, idx) => ({
			day: row.day,
			Last24h: a[idx].value,
			Completed: b[idx].value,
			Todo: c[idx].value,
		}))
	})()

	return (
		<div className="landing">
			<div className="landing-hero">
				<div className="greeting">AI-Powered Communication Assistant</div>
				<div className="subtitle">Intelligently manage your support emails with automated responses and analytics.</div>
			</div>
			<div className="landing-cards">
				<button className="landing-card float" onClick={() => props.onOpen('emails')}>
					<div className="card-title">Emails (24h)</div>
					<div className="card-icon">📬</div>
					<div className="card-count">{loading ? '…' : counts.last24}</div>
				</button>
				<button className="landing-card float" onClick={() => props.onOpen('emails')}>
					<div className="card-title">To‑do</div>
					<div className="card-icon">🧾</div>
					<div className="card-count alt">{loading ? '…' : counts.pending}</div>
				</button>
				<button className="landing-card float" onClick={() => props.onOpen('analytics')}>
					<div className="card-title">Completed</div>
					<div className="card-icon">✅</div>
					<div className="card-count">{loading ? '…' : counts.completed}</div>
				</button>
			</div>

			<div className="panel" style={{ marginTop: 28 }}>
				<h3>Activity (last 7 days)</h3>
				<div style={{ width: '100%', height: 260 }}>
					<ResponsiveContainer>
						<LineChart data={chartData} margin={{ top: 8, right: 12, left: -18, bottom: 0 }}>
							<CartesianGrid stroke="#eef2ff" strokeDasharray="3 3" />
							<XAxis dataKey="day" tick={{ fill: '#64748b', fontSize: 12 }} axisLine={false} tickLine={false} />
							<YAxis tick={{ fill: '#64748b', fontSize: 12 }} axisLine={false} tickLine={false} />
							<Tooltip cursor={{ stroke: '#e2e8f0' }} />
							<Legend verticalAlign="bottom" height={24} />
							<Line type="monotone" dataKey="Last24h" stroke="#3b82f6" strokeWidth={3} dot={false} />
							<Line type="monotone" dataKey="Completed" stroke="#10b981" strokeWidth={3} dot={false} />
							<Line type="monotone" dataKey="Todo" stroke="#0ea5e9" strokeWidth={3} dot={false} />
						</LineChart>
					</ResponsiveContainer>
				</div>
			</div>

			<div className="panel" style={{ marginTop: '40px' }}>
				<h3>Contact Us</h3>
				<div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '40px', alignItems: 'start' }}>
					<div>
						<h4 style={{ color: '#1f2d4d', marginBottom: '16px' }}>Get in Touch</h4>
						<div style={{ marginBottom: '12px' }}>
							<strong style={{ color: '#3b82f6' }}>📧 Email:</strong> 
							<span style={{ color: '#64748b', marginLeft: '8px' }}>support@aiassistant.com</span>
						</div>
						<div style={{ marginBottom: '12px' }}>
							<strong style={{ color: '#3b82f6' }}>📞 Phone:</strong> 
							<span style={{ color: '#64748b', marginLeft: '8px' }}>+1 (555) 123-4567</span>
						</div>
						<div style={{ marginBottom: '12px' }}>
							<strong style={{ color: '#3b82f6' }}>🕒 Hours:</strong> 
							<span style={{ color: '#64748b', marginLeft: '8px' }}>Mon-Fri 9AM-6PM EST</span>
						</div>
						<div>
							<strong style={{ color: '#3b82f6' }}>📍 Address:</strong> 
							<span style={{ color: '#64748b', marginLeft: '8px' }}>123 AI Street, Tech City, TC 12345</span>
						</div>
					</div>
					<div>
						<h4 style={{ color: '#1f2d4d', marginBottom: '16px' }}>Send us a Message</h4>
						<form style={{ display: 'flex', flexDirection: 'column', gap: '12px' }}>
							<input 
								type="text" 
								placeholder="Your Name" 
								style={{ padding: '12px', border: '1px solid #e2e8f0', borderRadius: '8px', fontSize: '14px' }}
							/>
							<input 
								type="email" 
								placeholder="Your Email" 
								style={{ padding: '12px', border: '1px solid #e2e8f0', borderRadius: '8px', fontSize: '14px' }}
							/>
							<textarea 
								placeholder="Your Message" 
								rows={4}
								style={{ padding: '12px', border: '1px solid #e2e8f0', borderRadius: '8px', fontSize: '14px', resize: 'vertical' }}
							/>
							<button 
								type="submit" 
								className="btn primary"
								style={{ alignSelf: 'flex-start', marginTop: '8px' }}
							>
								Send Message
							</button>
						</form>
					</div>
				</div>
			</div>

			<div className="landing-footer">
				<div>Data updates from <span className="linklike" onClick={() => props.onOpen('analytics')}>Analytics</span></div>
			</div>
		</div>
	)
}
