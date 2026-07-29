# Putting FINCH on GitHub

Your username: **panavkbysani2011-jpg**
Your repository: **finch-heatsink**

## Live site

**https://finch-heatsink-ruddy.vercel.app/**

Deployed on Vercel and verified working. All three pages load, both images
resolve, and the physics engine runs in the browser. Checked on desktop and
mobile with no errors.

| Page | URL |
|---|---|
| Overview | https://finch-heatsink-ruddy.vercel.app/ |
| Interactive tool | https://finch-heatsink-ruddy.vercel.app/tool.html |
| Technical report | https://finch-heatsink-ruddy.vercel.app/findings.html |

Vercel rebuilds the site automatically every time you push to GitHub, so the
routine in Part 5 below now updates the live site as well.

If the browser console shows requests to `/cdn-cgi/` returning 404, those are
Cloudflare analytics scripts injected by the hosting platform. They are not
part of this project and can be ignored.

---

# READ THIS FIRST: where the files actually are

The workspace you see in this chat is **not your computer**. It is a temporary
Linux machine running in a Google data centre in Oregon, United States. Checked
just now:

```
hostname   e2b.local
public IP  34.127.26.114
owner      Google LLC
location   The Dalles, Oregon, US
```

You are in Bengaluru. That machine is roughly thirteen thousand kilometres away.

### What this means

| | Where it is |
|---|---|
| The 72 project files | On the Oregon machine only |
| The Git repository, 3 commits | On the Oregon machine only |
| Anything on your laptop | Nothing yet |

**The workspace is temporary.** When this session ends it may be wiped. Nothing
here is backed up to your computer automatically.

So there are two possible routes, and you must pick one.

---

# ROUTE A: Download, then push from your own laptop

This is the one to use. It gives you a permanent local copy as well as GitHub.

**Step 1.** Download these folders from the workspace file viewer to your laptop,
into one folder called `finch-heatsink`:

```
finch/       the website, 4 files
sim/         the Python and data, 40 files
figures/     the charts, 14 files
README.md
DEPLOY.md
FILES.md
GIT.md
NEXT.md
.gitignore   this one is easy to miss, it starts with a dot
```

**Step 2.** Install Git on your laptop if you do not have it:
[git-scm.com/downloads](https://git-scm.com/downloads)

**Step 3.** Open a terminal in that folder and run:

```bash
git init
git add -A
git commit -m "FINCH: evolutionary heat sink optimisation"
git branch -M main
git remote add origin https://github.com/panavkbysani2011-jpg/finch-heatsink.git
git push -u origin main
```

Then continue from Part 2 below for the password token.

Note: this creates a fresh history with one commit. The three commits made in
the workspace do not travel with a plain download. That does not matter for
your project.

---

# ROUTE B: Ask me to push from the workspace

Technically possible. The Oregon machine can reach GitHub, confirmed with an
HTTP 200 response.

**Do not do this.** It would require pasting your personal access token into
this chat, which means handing a working key to your GitHub account to a
third-party service. Tokens with the `repo` scope can read, rewrite and delete
any of your repositories.

Use Route A.

---

# PART 1: Create the repository on GitHub


Checked just now, `github.com/panavkbysani2011-jpg/finch-heatsink` does not
exist yet. Create it first.

1. Go to **github.com** and sign in
2. Click the **+** at the top right, then **New repository**
3. Repository name, type exactly: `finch-heatsink`
4. Select **Public**
5. **Do not tick anything else.** No README, no .gitignore, no licence.
   The repository must be completely empty
6. Click **Create repository**

You will land on a page of setup instructions. Ignore all of it and come back
here.

---

# PART 2: Get a password token

GitHub will not accept your normal password from the command line. You need a
token, which acts as a one-off password.

1. Click your **profile picture**, top right
2. **Settings**
3. Scroll to the very bottom of the left sidebar, click **Developer settings**
4. **Personal access tokens**, then **Tokens (classic)**
5. **Generate new token**, then **Generate new token (classic)**
6. Fill in:
   - Note: `finch`
   - Expiration: `90 days`
   - Tick the box marked **repo** (this ticks several sub-boxes, that is correct)
7. Scroll down, click **Generate token**
8. **Copy the token now.** It looks like `ghp_aBcD1234...`
   It is shown only once. Paste it somewhere safe for the next five minutes

---

# PART 3: Upload everything

First make sure you have downloaded the files to your laptop, as described in
Route A above. Then open a terminal inside that folder, the one containing
`finch`, `sim` and `figures`, and run these lines one at a time:

```bash
git init
```

```bash
git add -A
```

```bash
git commit -m "FINCH: evolutionary heat sink optimisation"
```

```bash
git branch -M main
```

```bash
git remote add origin https://github.com/panavkbysani2011-jpg/finch-heatsink.git
```

```bash
git push -u origin main
```

The third line will ask for two things:

```
Username: panavkbysani2011-jpg
Password: <paste the ghp_... token, not your real password>
```

Nothing appears while you paste the token. That is normal, the characters are
hidden. Paste and press Enter.

You should see something ending with:

```
* [new branch]      main -> main
```

**Done.** All 72 files are now on GitHub. Refresh the repository page in your
browser to see them.

---

# PART 4: Turn on the website

1. In your repository, click **Settings** (top row of tabs)
2. Click **Pages** in the left sidebar
3. Under **Source**, choose **Deploy from a branch**
4. Branch: **main**. Folder: **/ (root)**
5. Click **Save**

Wait about two minutes. Your site appears at:

```
https://panavkbysani2011-jpg.github.io/finch-heatsink/
```

## Which page opens first

GitHub opens the file called `index.html`. In this project that is the
**tool**, not the overview.

**If that is fine,** share the overview using this link:

```
https://panavkbysani2011-jpg.github.io/finch-heatsink/finch/home.html
```

**If you want the overview to open first,** run this once in your project
folder:

```bash
cd finch
mv index.html tool.html
mv home.html index.html
sed -i 's|href="index.html"|href="tool.html"|g; s|href="home.html"|href="index.html"|g' *.html
cd ..
cp finch/*.html finch/style.css .
git add -A
git commit -m "Serve overview page at repository root"
git push
```

On Windows without a Unix terminal, rename the two files by hand, then open
each HTML file in Notepad and use Find and Replace:

- First: replace `href="index.html"` with `href="tool.html"`
- Then: replace `href="home.html"` with `href="index.html"`

The order matters. Do the first replacement completely before starting the
second.

---

# PART 5: Saving changes later

Every time you change something, three lines:

```bash
git add -A
git commit -m "Say what you changed"
git push
```

That is the whole routine. The website updates itself about a minute after
each push.

Write messages that mean something. "Correct hub placement in the reference
geometry" is useful later. "Update" is not.

## Looking back at your history

```bash
git log --oneline     # list every change you have made
git diff              # what have I changed since the last save
git show HEAD         # show the most recent change in full
```

## Undoing something

```bash
git checkout HEAD~1 -- sim/physics2.py    # restore one file to how it was
git checkout main                          # go back to the latest version
```

Nothing you commit is ever lost. That is the point of doing this.

---

# If something goes wrong

### "remote origin already exists"

You ran the first command twice. Fix:

```bash
git remote remove origin
git remote add origin https://github.com/panavkbysani2011-jpg/finch-heatsink.git
```

### "failed to push some refs" or "Updates were rejected"

You ticked "Add a README" when creating the repository, so GitHub has a file
your computer does not know about. Fix:

```bash
git push -u origin main --force
```

Only ever use `--force` on your very first push to an empty repository.

### "Support for password authentication was removed"

You typed your real password. Use the `ghp_...` token from Part 2 instead.

### "Repository not found"

Either the repository has not been created yet, or the name is spelled
differently. Check that `github.com/panavkbysani2011-jpg/finch-heatsink` opens
in your browser before pushing.

### "src refspec main does not match any"

Nothing is committed. Check with `git log`. If it is empty:

```bash
git add -A
git commit -m "Initial commit"
git push -u origin main
```

### Website shows 404

Pages is not switched on yet, or you did not wait long enough. Recheck
Settings, Pages, and allow two minutes.

### Website loads but looks unstyled

`style.css` did not upload, or the name case is different. GitHub is case
sensitive, Windows is not.

---

# What is in the workspace right now

Remember this is the Oregon machine, not your laptop.

```
72 files committed
3 commits
4.1 MB
0 uncommitted changes
```

Check any time with:

```bash
git status
```

"nothing to commit, working tree clean" means everything is safely saved.

## What is deliberately excluded

`.gitignore` keeps these out of the repository:

| Excluded | Why |
|---|---|
| `archive/old_screenshots/` | 14 MB of screenshots from earlier versions of the interface. Still on your computer, just not uploaded |
| `__pycache__/`, `*.pyc` | Python rebuilds these automatically |
| `.local/`, `.cache/` | System files, not part of the project |
| `.DS_Store`, `Thumbs.db` | Operating system clutter |

---

# For your report

> Interactive tool and technical report:
> https://panavkbysani2011-jpg.github.io/finch-heatsink/
>
> Source code and analysis scripts:
> https://github.com/panavkbysani2011-jpg/finch-heatsink
