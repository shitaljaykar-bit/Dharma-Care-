# Deployment and update guide

The site is a static page, so any static host works. This project uses GitHub and Vercel.

## First deployment

1. Push the repo to GitHub.
2. On vercel.com choose Add New, then Project, and import the repo.
3. Set Application Preset to **Other**. Leave build command, output directory and environment variables empty.
4. Click Deploy. A static file deploys in seconds.

## Updating the live site

From the project folder, in Command Prompt:

```
git add .
git status
git commit -m "describe the change"
git push
```

Check that `git status` lists only the files you meant to change. Vercel redeploys automatically after each push.

## Common problems

- **Pushed the wrong folder:** run Git commands only inside the project folder. Confirm with `dir` that you see `index.html`.
- **Push rejected:** run `git pull origin main --allow-unrelated-histories`, then push again.
- **Never commit secrets:** `.env` files are listed in `.gitignore`.
