# Deploying Millsta to Netlify

Netlify **does not** read files from your computer automatically. You send updates in one of two ways:

---

## Option 1: Deploy via Git (recommended)

If your Netlify site is connected to a Git repo (e.g. GitHub):

1. **Save your work** in Cursor/editor.

2. **Open Terminal** in your project folder and run these three commands:

   ```bash
   git add .
   git commit -m "Update site"
   git push
   ```

3. Netlify will **automatically** build and deploy when it sees the new push. Check your Netlify dashboard for the new deploy.

**First-time setup:** Make sure your Millsta project is in a Git repo and that the repo is connected to Netlify (Site settings → Build & deploy → Link repository).

---

## Option 2: Deploy from your computer (no Git)

1. In Terminal, from the Millsta folder, run:
   ```bash
   npm run build
   npx netlify deploy --prod --dir=dist
   ```
2. Log in or link your site when prompted. Your latest build is uploaded directly.

Use this when you’re not using Git or want a one-off deploy.

---

## If you see a blank page

- Netlify must **build** the site (run `npm run build`). It uses the `netlify.toml` in this repo to do that.
- If you use Git: push your latest code so Netlify builds from it; don’t upload the `dist` folder manually unless you use Option 2.
- In Netlify: **Site configuration → Build & deploy** should show Build command: `npm run build`, Publish directory: `dist`.
