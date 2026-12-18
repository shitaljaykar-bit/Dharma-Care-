# DharamCare (prototype)

Frontend-only prototype with synthetic data. Three views: Pilgrim, Dharamshala manager, Event administrator.
State is saved in the browser (localStorage). No server, no real data. Proposal only, not an approved service.

## Run locally
Double-click `index.html`.

## Put it on GitHub (first time)
1. Create an account at github.com, then click New repository. Name it `dharamcare`, keep it Public, do not add a README.
2. In a terminal inside this folder:
   git init
   git add .
   git commit -m "DharamCare prototype"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/dharamcare.git
   git push -u origin main
   (If asked to sign in, use the browser prompt, or a Personal Access Token as the password.)

## Deploy on Vercel (free)
1. Go to vercel.com and choose Continue with GitHub.
2. Add New, Project, import `dharamcare`.
3. Framework Preset: Other. Leave build settings empty. Click Deploy.
4. Vercel gives you a link like dharamcare-xxxx.vercel.app. Every `git push` redeploys it.

## Update later
   git add .
   git commit -m "describe the change"
   git push
