
import { useEffect, useState } from 'react'
import {
  getEvents,
  loginUser,
  registerUser,
  bookTickets,
  getMyBookings,
  cancelBooking,
} from './api'

function App() {
  const [events, setEvents] = useState([])
  const [bookings, setBookings] = useState([])
  const [search, setSearch] = useState('')
  const [selectedEvent, setSelectedEvent] = useState(null)
  const [ticketCount, setTicketCount] = useState(1)
  const [activeTab, setActiveTab] = useState('events')

  const [token, setToken] = useState(
    () => localStorage.getItem('access_token') || ''
  )
  const [user, setUser] = useState(
    () => localStorage.getItem('user_email') || ''
  )

  const [authMode, setAuthMode] = useState('login')
  const [showAuth, setShowAuth] = useState(false)
  const [name, setName] = useState('')
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')

  const [message, setMessage] = useState('')
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [submitting, setSubmitting] = useState(false)

  // Fetch events from backend
  async function fetchEvents() {
    try {
      setError('')
      const data = await getEvents()
      setEvents(data)
    } catch (err) {
      setError(err.message || 'Unable to load events.')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchEvents()
  }, [])

  // Fetch bookings after login
  async function fetchBookings(currentToken = token) {
    if (!currentToken) return

    try {
      const data = await getMyBookings(currentToken)
      setBookings(data)
    } catch (err) {
      setMessage(err.message || 'Unable to load bookings.')
    }
  }

  // Login or register
  async function handleAuth(event) {
    event.preventDefault()
    setSubmitting(true)
    setMessage('')

    try {
      if (authMode === 'register') {
        await registerUser(name, email, password)
      }

      const data = await loginUser(email, password)

      localStorage.setItem('access_token', data.access_token)
      localStorage.setItem('user_email', email)

      setToken(data.access_token)
      setUser(email)
      setShowAuth(false)
      setName('')
      setPassword('')
      setMessage('Login successful! You can now book tickets.')

      await fetchBookings(data.access_token)
    } catch (err) {
      setMessage(err.message || 'Authentication failed.')
    } finally {
      setSubmitting(false)
    }
  }

  // Logout
  function handleLogout() {
    localStorage.removeItem('access_token')
    localStorage.removeItem('user_email')

    setToken('')
    setUser('')
    setBookings([])
    setActiveTab('events')
    setMessage('You have been logged out.')
  }

  // Book tickets
  async function handleBooking() {
    if (!token) {
      setSelectedEvent(null)
      setShowAuth(true)
      setMessage('Please log in before booking tickets.')
      return
    }

    if (
      !Number.isInteger(ticketCount) ||
      ticketCount < 1 ||
      ticketCount > selectedEvent.available_seats
    ) {
      setMessage('Please enter a valid ticket quantity.')
      return
    }

    setSubmitting(true)

    try {
      await bookTickets(selectedEvent.id, ticketCount, token)

      setMessage('Your tickets have been booked successfully!')
      setSelectedEvent(null)
      setTicketCount(1)

      await fetchEvents()
      await fetchBookings()
    } catch (err) {
      setMessage(err.message || 'Booking failed.')
    } finally {
      setSubmitting(false)
    }
  }

  // Cancel booking
  async function handleCancel(bookingId) {
    if (!window.confirm('Are you sure you want to cancel this booking?')) {
      return
    }

    try {
      await cancelBooking(bookingId, token)
      setMessage('Booking cancelled successfully!')

      await fetchBookings()
      await fetchEvents()
    } catch (err) {
      setMessage(err.message || 'Cancellation failed.')
    }
  }

  // Search events
  const filteredEvents = events.filter((event) =>
    `${event.title} ${event.location} ${event.event_code}`
      .toLowerCase()
      .includes(search.toLowerCase())
  )

  // Format date
  function formatDate(date) {
    return new Date(date).toLocaleDateString('en-IN', {
      day: 'numeric',
      month: 'long',
      year: 'numeric',
    })
  }

  return (
    <div className="min-h-screen bg-slate-950 text-white">
      {/* Navigation */}
      <header className="border-b border-white/10 bg-slate-950/90">
        <div className="mx-auto flex max-w-7xl flex-wrap items-center justify-between gap-4 px-6 py-5">
          <a href="#" className="text-2xl font-bold tracking-tight">
            <span className="text-violet-400">Event</span>ly
          </a>

          <nav className="flex flex-wrap items-center gap-3">
            <button
              onClick={() => setActiveTab('events')}
              className={`rounded-lg px-4 py-2 text-sm ${
                activeTab === 'events'
                  ? 'bg-violet-600 text-white'
                  : 'text-slate-300 hover:bg-white/10'
              }`}
            >
              Explore Events
            </button>

            <button
              onClick={() => {
                if (!token) {
                  setMessage('Please log in to view your bookings.')
                  setShowAuth(true)
                  return
                }

                setActiveTab('bookings')
                fetchBookings()
              }}
              className={`rounded-lg px-4 py-2 text-sm ${
                activeTab === 'bookings'
                  ? 'bg-violet-600 text-white'
                  : 'text-slate-300 hover:bg-white/10'
              }`}
            >
              My Bookings
            </button>

            {token ? (
              <>
                <span className="hidden text-xs text-slate-400 md:inline">
                  {user}
                </span>
                <button
                  onClick={handleLogout}
                  className="rounded-lg border border-white/20 px-4 py-2 text-sm hover:bg-white/10"
                >
                  Logout
                </button>
              </>
            ) : (
              <button
                onClick={() => {
                  setAuthMode('login')
                  setShowAuth(true)
                }}
                className="rounded-lg border border-white/20 px-4 py-2 text-sm hover:bg-white/10"
              >
                Login / Register
              </button>
            )}
          </nav>
        </div>
      </header>

      <main className="mx-auto max-w-7xl px-6 py-12">
        {/* Hero */}
        <section className="mb-12 rounded-3xl border border-violet-400/20 bg-gradient-to-br from-violet-950 via-slate-900 to-slate-950 px-8 py-16 md:px-14">
          <p className="mb-4 text-sm font-semibold uppercase tracking-[0.25em] text-violet-300">
            Discover. Book. Experience.
          </p>

          <h1 className="max-w-3xl text-4xl font-bold leading-tight md:text-6xl">
            Make every moment an event worth remembering.
          </h1>

          <p className="mt-5 max-w-2xl text-slate-300">
            Find exciting events, reserve your seats and get ready for
            experiences that matter.
          </p>

          <button
            onClick={() => {
              setActiveTab('events')
              document.getElementById('events')?.scrollIntoView({
                behavior: 'smooth',
              })
            }}
            className="mt-8 rounded-xl bg-violet-600 px-6 py-3 font-semibold hover:bg-violet-500"
          >
            Explore Events →
          </button>
        </section>

        {/* Notifications */}
        {message && (
          <div className="mb-6 rounded-xl border border-violet-400/30 bg-violet-400/10 p-4 text-violet-200">
            {message}
            <button
              onClick={() => setMessage('')}
              className="ml-4 font-bold"
            >
              ×
            </button>
          </div>
        )}

        {/* Events */}
        {activeTab === 'events' ? (
          <section id="events">
            <div className="mb-8 flex flex-col justify-between gap-5 md:flex-row md:items-end">
              <div>
                <p className="text-sm font-medium text-violet-300">
                  FIND YOUR NEXT EXPERIENCE
                </p>

                <h2 className="mt-2 text-3xl font-bold">
                  Upcoming Events
                </h2>

                <p className="mt-2 text-slate-400">
                  Browse events and find something you love.
                </p>
              </div>

              <input
                type="text"
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                placeholder="Search events or locations..."
                className="w-full rounded-xl border border-white/10 bg-slate-900 px-5 py-3 text-white outline-none placeholder:text-slate-500 focus:border-violet-500 md:w-80"
              />
            </div>

            {loading && (
              <p className="py-16 text-center text-slate-400">
                Loading events...
              </p>
            )}

            {error && (
              <p className="py-10 text-center text-red-400">
                {error}
              </p>
            )}

            {!loading && !error && (
              <>
                <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
                  {filteredEvents.map((event) => (
                    <article
                      key={event.id}
                      className="overflow-hidden rounded-2xl border border-white/10 bg-slate-900 transition hover:-translate-y-1 hover:border-violet-400/50"
                    >
                      <div className="flex h-40 items-end bg-gradient-to-br from-violet-700 via-indigo-800 to-slate-900 p-6">
                        <span className="rounded-lg bg-black/30 px-3 py-1 text-xs font-semibold tracking-wider">
                          {event.event_code}
                        </span>
                      </div>

                      <div className="p-6">
                        <h3 className="text-xl font-bold">
                          {event.title}
                        </h3>

                        <p className="mt-3 min-h-16 text-sm leading-6 text-slate-400">
                          {event.description || 'Join us for this event.'}
                        </p>

                        <div className="mt-5 space-y-3 text-sm text-slate-300">
                          <p>📅 {formatDate(event.event_date)}</p>
                          <p>📍 {event.location}</p>
                          <p>
                            🎟️ {event.available_seats} seats available
                          </p>
                        </div>

                        <button
                          onClick={() => {
                            setSelectedEvent(event)
                            setTicketCount(1)
                          }}
                          disabled={event.available_seats < 1}
                          className="mt-6 w-full rounded-xl bg-violet-600 py-3 font-semibold hover:bg-violet-500 disabled:bg-slate-700"
                        >
                          Book Tickets
                        </button>
                      </div>
                    </article>
                  ))}
                </div>

                {filteredEvents.length === 0 && (
                  <p className="py-16 text-center text-slate-400">
                    No events found.
                  </p>
                )}
              </>
            )}
          </section>
        ) : (
          /* My Bookings */
          <section>
            <h2 className="text-3xl font-bold">My Bookings</h2>

            <p className="mt-2 text-slate-400">
              Manage your event reservations.
            </p>

            <div className="mt-8 grid gap-5 md:grid-cols-2">
              {bookings.map((booking) => (
                <article
                  key={booking.id}
                  className="rounded-2xl border border-white/10 bg-slate-900 p-6"
                >
                  <h3 className="text-xl font-bold">
                    Booking #{booking.id}
                  </h3>

                  <div className="mt-4 space-y-2 text-sm text-slate-300">
                    <p>Event ID: {booking.event_id}</p>
                    <p>Tickets: {booking.tickets}</p>
                    <p>Booking status: {booking.status}</p>
                    <p>
                      Booking date: {formatDate(booking.booking_date)}
                    </p>
                  </div>

                  {booking.status === 'confirmed' && (
                    <button
                      onClick={() => handleCancel(booking.id)}
                      className="mt-5 rounded-lg border border-red-400/40 px-4 py-2 text-sm text-red-300 hover:bg-red-400/10"
                    >
                      Cancel Booking
                    </button>
                  )}
                </article>
              ))}
            </div>

            {bookings.length === 0 && (
              <p className="mt-8 text-slate-400">
                You have no bookings yet.
              </p>
            )}
          </section>
        )}
      </main>

      {/* Authentication Modal */}
      {showAuth && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/70 p-4">
          <form
            onSubmit={handleAuth}
            className="w-full max-w-md rounded-2xl border border-white/10 bg-slate-900 p-7"
          >
            <div className="flex items-center justify-between">
              <h2 className="text-2xl font-bold">
                {authMode === 'login' ? 'Welcome Back' : 'Create Account'}
              </h2>

              <button
                type="button"
                onClick={() => setShowAuth(false)}
                className="text-2xl text-slate-400"
              >
                ×
              </button>
            </div>

            <p className="mt-2 text-sm text-slate-400">
              {authMode === 'login'
                ? 'Login to book your favourite events.'
                : 'Register to start booking events.'}
            </p>

            {authMode === 'register' && (
              <input
                type="text"
                required
                minLength="2"
                maxLength="100"
                placeholder="Full name"
                value={name}
                onChange={(e) => setName(e.target.value)}
                className="mt-6 w-full rounded-xl border border-white/10 bg-slate-950 px-4 py-3 outline-none focus:border-violet-500"
              />
            )}

            <input
              type="email"
              required
              placeholder="Email address"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              className="mt-4 w-full rounded-xl border border-white/10 bg-slate-950 px-4 py-3 outline-none focus:border-violet-500"
            />

            <input
              type="password"
              required
              minLength="8"
              maxLength="128"
              placeholder="Password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              className="mt-4 w-full rounded-xl border border-white/10 bg-slate-950 px-4 py-3 outline-none focus:border-violet-500"
            />

            <button
              type="submit"
              disabled={submitting}
              className="mt-6 w-full rounded-xl bg-violet-600 py-3 font-semibold hover:bg-violet-500 disabled:opacity-50"
            >
              {submitting
                ? 'Please wait...'
                : authMode === 'login'
                  ? 'Login'
                  : 'Register'}
            </button>

            <p className="mt-5 text-center text-sm text-slate-400">
              {authMode === 'login'
                ? "Don't have an account?"
                : 'Already have an account?'}
              <button
                type="button"
                onClick={() =>
                  setAuthMode(
                    authMode === 'login' ? 'register' : 'login'
                  )
                }
                className="ml-2 font-semibold text-violet-400 hover:text-violet-300"
              >
                {authMode === 'login' ? 'Register' : 'Login'}
              </button>
            </p>
          </form>
        </div>
      )}

      {/* Booking Modal */}
      {selectedEvent && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/70 p-4">
          <div className="w-full max-w-md rounded-2xl border border-white/10 bg-slate-900 p-7 shadow-2xl">
            <div className="flex items-start justify-between gap-4">
              <div>
                <p className="text-sm text-violet-300">
                  RESERVE YOUR SEATS
                </p>

                <h2 className="mt-2 text-2xl font-bold">
                  {selectedEvent.title}
                </h2>
              </div>

              <button
                onClick={() => setSelectedEvent(null)}
                className="text-2xl text-slate-400"
              >
                ×
              </button>
            </div>

            <p className="mt-4 text-sm text-slate-400">
              {selectedEvent.available_seats} seats currently available.
            </p>

            <label className="mt-6 block text-sm font-medium">
              Number of tickets
            </label>

            <input
              type="number"
              min="1"
              max={selectedEvent.available_seats}
              value={ticketCount}
              onChange={(e) =>
                setTicketCount(Number(e.target.value))
              }
              className="mt-2 w-full rounded-xl border border-white/10 bg-slate-950 px-4 py-3 outline-none focus:border-violet-500"
            />

            <button
              onClick={handleBooking}
              disabled={
                submitting ||
                !Number.isInteger(ticketCount) ||
                ticketCount < 1 ||
                ticketCount > selectedEvent.available_seats
              }
              className="mt-6 w-full rounded-xl bg-violet-600 py-3 font-semibold hover:bg-violet-500 disabled:opacity-50"
            >
              {submitting ? 'Processing...' : 'Confirm Booking'}
            </button>

            <button
              onClick={() => setSelectedEvent(null)}
              className="mt-3 w-full rounded-xl border border-white/10 py-3 text-slate-300 hover:bg-white/5"
            >
              Cancel
            </button>
          </div>
        </div>
      )}

      <footer className="mt-16 border-t border-white/10 px-6 py-8 text-center text-sm text-slate-500">
        © 2026 Evently. Event Ticket Booking System.
      </footer>
    </div>
  )
}

export default App
