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

