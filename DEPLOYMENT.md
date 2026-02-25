# 🚀 Deploying to Vercel

This guide will help you deploy your duplicate image finder to Vercel.

## Prerequisites

- Git installed on your computer
- GitHub account
- Vercel account (free tier is fine)

## Step 1: Initialize Git Repository

Open terminal in your project directory and run:

```bash
cd "C:\Users\3520  dell\.gemini\antigravity\scratch\duplicate-image-finder"
git init
git add .
git commit -m "Initial commit: Duplicate Image Finder"
```

## Step 2: Push to GitHub

1. Create a new repository on GitHub (https://github.com/new)
2. Name it `duplicate-image-finder`
3. Don't initialize with README or .gitignore
4. Copy the commands and run them:

```bash
git remote add origin https://github.com/YOUR_USERNAME/duplicate-image-finder.git
git branch -M main
git push -u origin main
```

## Step 3: Connect to Vercel

### Option A: Using Vercel Dashboard (Easiest)

1. Go to https://vercel.com and sign in
2. Click "Add New" → "Project"
3. Import your GitHub repository
4. Vercel will auto-detect it's a Python app
5. Click "Deploy"

### Option B: Using Vercel CLI

1. Install Vercel CLI:
```bash
npm install -g vercel
```

2. Login to Vercel:
```bash
vercel login
```

3. Deploy:
```bash
vercel
```

4. Follow the prompts:
   - Set up and deploy? **Y**
   - Which scope? *Select your account*
   - Link to existing project? **N**
   - Project name? *Press enter (uses folder name)*
   - In which directory is your code? **.**
   - Want to override settings? **N**

5. For production deployment:
```bash
vercel --prod
```

## Step 4: Verify Deployment

After deployment completes, Vercel will give you a URL like:
```
https://duplicate-image-finder-abc123.vercel.app
```

Open it in your browser and test:
1. Upload some images
2. Click "Find Duplicates"
3. Verify the results display correctly

## Environment Variables (Optional)

If needed, you can add environment variables in Vercel dashboard:
1. Go to your project settings
2. Navigate to "Environment Variables"
3. Add any secrets or configuration

## Troubleshooting

### Build Fails
- Check build logs in Vercel dashboard
- Ensure all dependencies are in `requirements.txt`
- Verify Python version compatibility

### Images Not Loading
- Check that `/tmp` directory is being used for uploads
- Verify static files are being served correctly

### Slow Cold Starts
- First request may be slow (cold start)
- Subsequent requests will be faster
- Consider Vercel Pro for better performance

## Custom Domain (Optional)

1. Go to project settings in Vercel
2. Click "Domains"
3. Add your custom domain
4. Follow DNS configuration instructions

## Continuous Deployment

Vercel automatically deploys when you push to GitHub:

```bash
# Make changes to your code
git add .
git commit -m "Update feature"
git push
```

Vercel will automatically build and deploy the new version!

## Cost

- **Free Tier**: 100GB bandwidth/month, serverless functions
- **Pro**: $20/month for better performance and analytics

Your app should work perfectly on the free tier! 🎉
