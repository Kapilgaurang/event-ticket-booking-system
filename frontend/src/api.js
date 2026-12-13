
const API_BASE_URL = 'http://127.0.0.1:8000/api'

export async function getEvents() {
  const response = await fetch(`${API_BASE_URL}/events/`)

  if (!response.ok) {
    throw new Error('Failed to fetch events')
  }

  return response.json()
}

export async function loginUser(email, password) {
  const response = await fetch(`${API_BASE_URL}/auth/login`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ email, password }),
  })

  const data = await response.json()

  if (!response.ok) {
    throw new Error(data.detail || 'Login failed')
  }

  return data
}

export async function registerUser(name, email, password) {
  const response = await fetch(`${API_BASE_URL}/auth/register`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ name, email, password }),
  })

  const data = await response.json()

  if (!response.ok) {
    throw new Error(data.detail || 'Registration failed')
  }

  return data
}

export async function bookTickets(eventId, tickets, token) {
  const response = await fetch(
    `${API_BASE_URL}/events/${eventId}/book`,
    {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify({ tickets }),
    }
  )

  const data = await response.json()

  if (!response.ok) {
    throw new Error(data.detail || 'Booking failed')
  }

  return data
}

export async function getMyBookings(token) {
  const response = await fetch(`${API_BASE_URL}/bookings/me`, {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  })

  const data = await response.json()

  if (!response.ok) {
    throw new Error(data.detail || 'Unable to fetch bookings')
  }

  return data
}

export async function cancelBooking(bookingId, token) {
  const response = await fetch(
    `${API_BASE_URL}/bookings/${bookingId}/cancel`,
    {
      method: 'POST',
      headers: {
        Authorization: `Bearer ${token}`,
      },
    }
  )

  const data = await response.json()

  if (!response.ok) {
    throw new Error(data.detail || 'Cancellation failed')
  }

  return data
}
