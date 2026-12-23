# Biometric Attendance System — Frontend

React 19 + Vite + Tailwind CSS client for the Biometric Attendance System.

## Setup

```bash
npm install
cp .env.example .env   # PowerShell: Copy-Item .env.example .env
npm run dev
```

Set `VITE_API_BASE_URL` in `.env` to the Django API root, including the `/api` prefix:

```env
VITE_API_BASE_URL=http://127.0.0.1:8000/api
```

## Scripts

| Command | Purpose |
| :--- | :--- |
| `npm run dev` | Start the Vite development server |
| `npm run build` | Type-check and build for production |
| `npm run lint` | Run ESLint over the project |
| `npm run preview` | Preview the production build locally |

## Source Layout

- `src/api/axios.js` — Axios instance; attaches the JWT access token and redirects to `/login` on `401`.
- `src/context/` — auth, theme and toast notification providers.
- `src/components/` — layout, sidebar, modals and student analytics widgets.
- `src/pages/auth/` — login, signup and email-verification result screens.
- `src/pages/student/` — student dashboard, face enrolment and attendance history.
- `src/pages/host/` — host dashboard, event management, live session, live tracking and reports.
- `src/pages/common/` — shared profile and live face check-in pages.

