# VeriForge 2.0 — demonstration build

A no-build static frontend and Python backend adapted from the Colab workflow. The notebook used Gemini, Icarus Verilog, Yosys, Graphviz and manually/AI-generated testbenches. This version consolidates these components into an app. No API credentials are included.

## Fastest deployment: Render only (recommended for the deadline)
1. Extract the ZIP. Upload the **contents of the veriforge folder** to a new GitHub repository (the Dockerfile must be at its root).
2. On https://dashboard.render.com/ select New → Web Service, connect your repository, choose Docker runtime and the Free instance type if offered. Set health check path `/api/health`.
3. In Environment Variables add `GEMINI_API_KEY` (your existing key from Colab Secrets), `GEMINI_MODEL` (`gemini-3.8-flash`, or another supported model visible in your AI Studio account), and `DEMO_TOKEN` (a long random password you choose). Do not commit these to GitHub. The Dockerfile installs all EDA tools. Click deploy.
4. Open the Render URL, click **2:1 multiplexer** or **4-bit adder**. Check all three status cards, waveform, schematic, expected truth table and netlist. Enter your demo token in the website for AI generation. The token is sent over HTTPS and held only in the input field.
5. Test AI generation with “Design a 4-bit ripple carry adder with carry in and carry out”. Download both files. AI output is not verified on the hosted server.

Alternative: use New → Blueprint with render.yaml and supply the API key; retrieve the generated DEMO_TOKEN from the service environment settings. Free services may cold-start and are subject to quotas.

## Optional Vercel frontend
Once Render works, set `window.VERIFORGE_API = 'https://YOUR-SERVICE.onrender.com';` in `web/config.js`, commit. In Vercel import the GitHub repository, set root directory `web`, framework Other, no build command, output directory `.`. Deploy. Add `FRONTEND_ORIGIN=https://YOUR-VERCEL-DOMAIN.vercel.app` to Render environment variables (exact origin, no slash). The Render backend remains necessary. For the deadline, a single Render service is simpler.

## Local development
Linux / WSL: install `python3 iverilog yosys graphviz` via apt, then `python3 server.py` and visit http://127.0.0.1:8000. Set GEMINI_API_KEY, GEMINI_MODEL and DEMO_TOKEN in shell environment to enable AI generation. With Docker: `docker build -t veriforge .` then `docker run --rm -p 127.0.0.1:8000:8000 -e GEMINI_API_KEY -e DEMO_TOKEN veriforge`. Export these variables in your shell first.

## Execution boundary (important)
Public execution is restricted to five built-in reference designs. Their expected outputs are independently computed in Python and compared by exhaustive self-checking Verilog testbenches. Arbitrary Gemini output is never executed on hosted services. This is deliberate: resource limits and a container are not sufficient isolation for untrusted HDL. The AI endpoint is protected with a shared demo token, but the public example endpoint can still be abused; the app allows one job at a time. This is a prototype, not a multi-tenant production service.

If you explicitly want to run AI code you have reviewed and trust, on a disposable Linux/WSL machine start `HOST=127.0.0.1 LOCAL_REVIEWED_EXECUTION=1 python3 server.py`. Never expose this mode on a network or proxy it publicly. It is NOT a security sandbox. Generated HDL can access local files or run harmful operations through simulator features. Use only reviewed trusted code, ideally in a disposable offline VM without secrets. After a run, AI repair can be requested manually and the revised code reviewed before another run. No automatic execution of repairs.

## Features and limitations
- AI generation via Gemini REST JSON; configurable model. Real API calls require credentials and available quota.
- Verilog and self-checking testbench generation, syntax highlighting, copy and individual file downloads. Export files triggers individual downloads (browser may ask permission).
- Actual Icarus compile and simulate, Yosys synthesis/netlist and Graphviz PNG, VCD waveform viewing, expected truth table for reference circuits only.
- Reference ALU tests 1024 combinations, adder/comparator 256, mux/full adder 8. Testbench result is not a formal proof. The full adder packs carry and sum in y[1:0]. ALU operations 0 add, 1 subtract, 2 AND, 3 OR (modulo 16).
- Waveform display limits signals and transitions for performance; VCD export capped at 2 MB. Zoom shows early time interval. Truth table is expected values, not a capture of simulated outputs. Synthesis status includes the Yosys diagram generation step.
- Automatic repair is user-triggered and available in local reviewed mode only. No production sandbox, authentication system or formal verification.

## Troubleshooting
- API 403/401: check key and access; demo token is separate from API key.
- API 404: choose a model available to your account; API 429: quota/rate limit; use built-in reference examples for the presentation.
- Backend busy: one job at a time; retry after current job completes.
- Tools missing locally: install EDA packages or use Docker.
- Vercel CORS: verify config.js and exact FRONTEND_ORIGIN on Render. Redeploy both as needed.
- Free backend cold start: open the Render URL before presentation.

## Tests
Run `python3 -m unittest discover -s tests -v`. EDA integration tests skip if binaries are absent. Live Gemini API and cloud hosting require your account and must be tested after deployment.
